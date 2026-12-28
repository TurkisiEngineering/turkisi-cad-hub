# D21 · Enine kuşak ve pabuç seçimi

**Öneri.** Dolu pabucu, 13 mm ve 7 mm yükseklikte iki sıra içi boş şapka kesitli titanyum nervürle karşılaştırın. 619 N yükte temas konumuna göre en yüksek sehim yaklaşık %39 azalırken doğrudan ana pabuç üstünde sehim yaklaşık %9 artıyor. Bu aday yalnızca hesaplandı. Mevcut [CAD geometrisi](../src/wheels.py) dolu pabuç taşıyor.

![Çevresel konuma göre kuşak esnemesi](../gorsel/bridge.png)

## Gerçek kesitten sınır modeline

[Petek hesabı](flex.md) iki levhanın kendi düzlemlerindeki hareketi inceliyor. Burada 8 mm NiTi levhaların orta düzlemlerini 180 mm aralıklı basit mesnet kabul ettim. Kuşağı çevresi 2π × 286 mm, kalınlığı 2 mm olan açılmış periyodik bir plakayla temsil ettim. Kavis kaynaklı membran etkisi, 25 mm kenar taşmaları ve levha hareketi bu çözümde yok. D10'a doğrudan eklenemez. [Ti-6Al-4V verisi](https://maher.com/media/pdfs/ti-6al-4v-datasheet-rev-01.pdf#page=2) için 114 GPa ve 4,43 g/cm³, Poisson oranı için 0,33 varsayıldı.

İki levhanın ortasındaki 5 × 22 mm eş basınçlı iz, çevrede bir adım boyunca 101 konuma taşındı. 619 N üst yük [arazi hesabından](terrain.md) geliyor. 89,85 mm aralıklı enine kirişler, kuşağa tam bağlı çizgisel rijitliklerdir. Dolu pabucun 8,04 ve 5,40 mm uç genişlikleri ile 13 mm yüksekliği CAD'den yaklaşık düzleştirildi. Adayda iki nervürün her biri 8 mm genişlikte ve 1,2 mm cidarlı. Kuşak alt yüzü kapatıyor. Ana pabuçların ortasına birer kısa nervür ekleniyor.

Kirchhoff plakasının D = Et³/[12(1−ν²)] rijitliği çevrede Fourier, eksende sinüs açılımıyla çözüldü. Her kirişte ek enerji EI × ∫(∂²w/∂y²)²dy/2 olarak eklendi. Birlikte eğilen kuşak genişliğinin 20 mm olduğu kabulünde, kuşağın kendi eğilme payı düşüldükten sonra ek I değerleri sırasıyla 2.587, 2.054 ve 530 mm⁴. Çevresel harmonik sınırı 240'tan 420'ye, enine sınır 25'ten 45'e çıkarılınca temas sehmi eğrileri arasındaki en büyük fark kaba ağ tepesinin %0,02'sinden küçük kaldı. Bu yakınsama yerel gerilme veya bağ rijitliğini doğrulamaz.

## 619 N altında karşılaştırma

| Model | Ana pabuç, mm | Adım ortası, mm | En yüksek, mm | Kuşak eksenel eğilme tepe değeri, MPa |
|---|---:|---:|---:|---:|
| Dolu pabuç | 0,225 | 0,771 | 0,771 | 184 |
| İki şapka | 0,246 | 0,443 | 0,470 | 132 |
| Kiriş katkısı kaldırılmış | 3,938 | 3,938 | 3,938 | 320 |

Kirişsiz son satırda sehim kalınlığı aştığı için doğrusal yaklaşım yalnızca hassasiyet göstergesidir. Tek noktalı sert kaya, darbe ve kayma dahil edilmedi. Birlikte çalışan flanş genişliği 10–35 mm arasında değiştirilince dolu model tepe sehmi 0,810–0,744 mm, adayınki 0,530–0,437 mm arasında değişti. Nervür dış lifi gerilmesi nominal 20 mm flanşta 93 MPa'dan 128 MPa'a yükseliyor. Dünya'da 820 kg eşit dağılımlı araç için 1.340 N altında aynı doğrusal model sırasıyla 1,67 ve 1,02 mm tepe sehmi verir.

## Kararsızlık ve kütle

[MIT plaka kararlılığı notundaki](https://ocw.mit.edu/courses/2-081j-plates-and-shells-spring-2007/1bd32d641a2b41ca518591d981405393_lecturenote.pdf#page=80) dört kenarı basit mesnetli, düzgün basınçlı panel için σcr = kπ²D/(tb²) ve k = minₘ(mb/L + L/mb)² kullanıldı. Açık panel eni b yaklaşık 81,8 mm'den 36,9 mm'ye düşünce ideal eksenel basınç eşiği 254 MPa'dan 1.236 MPa'a çıkıyor. Bu ikinci sayı malzeme akmadan gerçekleşmeyebilir. Gerçek gerilme düzensiz ve eğilme ağırlıklıdır. Burkulma eşiğinin tablodaki yüzey gerilmesine oranı emniyet katsayısı olarak kullanılamaz.

228 mm uzunlukta 20 dolu trapez pabuç 1,764 kg, 20 yüksek ve 20 alçak şapka toplamı 1,241 kg hesaplandı. Bağlantılar hariç tasarruf teker başına 0,523 kg, altı tekerde 3,14 kg. Yeni kaynak boyu, kısmi ayrılma, boşlukta taş birikmesi ve çekiş değişimi test edilmeli. İlk deneyde sıcak ve soğuk çevrim sonrası levha ortasında ve kenar taşmasında kaya yükü uygulayın. Kuşak sehim haritası ile kaynak kökü gerinimini birlikte ölçün.

[Çözüm kaynağı](../src/bridge.py) · [Dört yük ve konum taraması](../sim/bridge.csv)

