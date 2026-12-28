# D01 · Kaya geçişi ve rocker-bogie yükleri

**Karar.** Dört kaya üzerindeki 5 m geçişte altı teker aynı anda geometrik temas sağlayabildi. İlk kayaya çıkışta seçilen yük paylaşımının gerektirdiği yerel sürtünme katsayısı 0,865'e ulaştı. Kaymayı ölçmeden bu rotayı araç için güvenli ilan edemeyiz.

![Dört kaya geçişinde gövde ve teker yükleri](../gorsel/terrain.png)

## Çözüm ve geometri

Yavaş, doğrusal sürüşü 10 mm aralıklı 501 konumda çözdük. Gövde dönüşü önce yerel X etrafında yatış, sonra Y etrafında yunuslamadır. Her rocker ana mil merkezi (0, ±835, 850) mm, arka bogie mili (−550, ±867, 610) mm'dir. Teker merkezleri düz zeminde x = 1100, 0, −1100 mm, y = ±1110 mm, z = 300 mm'dir. Ön kolun yatay moment kolu bogie kolunun iki katıdır. Diferansiyel, gövdeye göre iki rocker açısının toplamını sıfıra bağlar. Bu seçim [R07](../arastirma/07.md) ve [Bickler patentindeki](https://patents.google.com/patent/US4840394A/en) ortalama alma ilkesini uygular.

Teker zarfı 300 mm yarıçaplı, 230 mm genişliğinde rijit silindirdir. Her kaya üst yarım elipsoiddir. Solda 165 ve 115 mm, sağda 130 ve 95 mm yükseklik seçildi. Silindir üzerindeki her çevre açısı için eksen boyunca elipsoid denklemini en küçük yapan noktayı teker genişliğiyle sınırladık. Alt yayda bu değerin en küçüğünü aradık ve yatay zeminin temasını da denedik. Altı teker için boşlukları birlikte sıfırlayan altı bilinmeyen gövde yükselmesi, yatış, yunuslama, sol rocker ve iki göreli bogie açısıdır. Teker dönüşü, taşıyıcının dönüşü de hesaba katılarak temasın ileri teğetindeki hızı sıfırlayacak biçimde sayısal olarak tümleştirildi. Yanal kayma serbesttir.

## Benzetim sonucu

| Büyüklük | En düşük | En yüksek |
|---|---:|---:|
| Gövde referansı yükselmesi | 0 mm | 64,15 mm |
| Yatış | −1,81° | +2,17° |
| Yunuslama | −3,72° | +3,27° |
| Sol rocker | −2,80° | +2,84° |
| Sol bogie | −10,48° | +5,60° |
| Sağ bogie | −5,80° | +4,42° |
| Düşey bileşke | 341,3 N | 661,9 N |
| Zemine dik kuvvet | 281,4 N | 619,3 N |

## Kuvvet hesabı ve sınırlar

Bu alt model 820 kg kütleyi gövdede (0, 0, 850) mm noktasında toplar. Sabitlenmiş kol ve hareketsiz yük varsayımı geçerlidir. Düz zeminde teker başına 820 × 3,71 / 6 = 507,0 N düşer. Dünya'da aynı kütleyle yaklaşık 1341 N elde edilir. Altı temas bileşkesini düşey seçtik. Ağırlık, iki devrilme momenti, diferansiyelin karşılıklı hareketi ve iki bogie ekseni için altı denge denklemini çözdük. Tahrik torkunu sağlayan motorlar ideal kabul edildi. Teker darbesi, yerel ezilme, bağlantı ataleti, zemin batması ve direksiyon dönüşü bu çözümün dışındadır.

Temas normali n için kuvvetin yüzeye dik bileşeni Fz × nz, sürtünme talebi ise √(nx² + ny²) / nz olur. En yüksek oran x = 130 mm'de oluştu. Farklı motor torku dağılımları bu talebi değiştirebilir. Sert silindirin kenar temasına geçişi grafikteki keskin yük değişimlerinin bir nedenidir. Bunlar gerçek darbe kuvveti ölçümü olarak kullanılmamalıdır.

## Sayısal sınama ve fiziksel test

Tüm adımlarda teker tepkileri pozitiftir. Çözümün ölçeklenmiş temas kalıntısı 10⁻⁶ mm'nin altındadır. CSV yeniden açılarak 51 konumda, her teker için 3001 açıyla ayrı bir yay taraması yapıldı. En büyük yükseklik eşdeğeri farkı 0,000054 mm'nin altında kaldı. Bu sonuç sayısal tutarlılığı gösterir. İmalat hassasiyeti, fiziksel temas veya hareket güvenliği için bir tahmin vermez.

Fiziksel sınama için kütleyi koruyup ağırlığı azaltan askı, altı eksen yük ölçümü ve hareket takibi kullanılmalı. Kaya üstündeki kayma ve komut torkları ölçülmeli. Eşit teker hızını, temas yönünden türetilen ayrı hızlarla karşılaştırın. Ardından deneyi gevşek zeminde yineleyin. Dünya'daki askı zeminin kendi ağırlığını azaltmaz. [R08 zemin araştırması](../arastirma/08.md) ve [R11 teker hasarı](../arastirma/11.md) bu ayrımın nedenlerini ele alır.

## Yeniden üretim

Proje kökünde `.venv/Scripts/python.exe src/terrain.py` çalıştırın. Yalnız teslim verilerini denetlemek için `--check` ekleyin. [CSV](../sim/terrain.csv) uzunlukları mm, açıları derece, kuvvetleri N cinsinden verir. [Film verisinde](../sim/terrain.json) `L` ve `R` gövdeye göre, `B_L` ve `B_R` rocker'a göre +Y dönüşüdür. `spin` taşıyıcıya göre sol ön, orta, arka ve ardından sağ ön, orta, arka sırasındadır. Konum örnekleri belirli bir sürüş süresini dayatmaz.
