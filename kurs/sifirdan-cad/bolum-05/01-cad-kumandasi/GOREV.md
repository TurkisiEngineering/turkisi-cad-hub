# CAD kısayol kumandası · 3 tuş + 1 kadran

**Amaç** — Sol elinle görünüş değiştir, kesit aç ve modeli ekrana sığdır. Kadranı çevirince yakınlaştır, basınca görünüşü sıfırla. Sağ elin farede kalsın.

![Kasa tasarımına girecek gerçek bileşenlerin yerleşimi](referans.png)

## Ajana verilecek görev

> `referans.step` dosyasını aç ve beş bileşenin yerleşimini ölç. Her birini ayrı tut. Kaynak parçaları ve konumlarını koruyarak en fazla 100 × 58 × 34 mm ölçüsünde, masada kullanılacak bir CAD kumandası tasarla. Arka yüzde USB-C erişimi, ön sırada üç değiştirilebilir tuş başlığı, sağda kavraması kolay bir D mil kadranı olsun. Kasayı alt gövde ve sökülebilir üst plaka olarak tasarla. Kartların nasıl sabitleneceğini, kabloların nereden geçeceğini ve hangi sırayla monte edileceğini göster.
>
> Önce yerleşim ve darboğazları raporla. Ardından kasayı tasarla. Yeni parçaları ayrı katılar olarak bırak. Dış ölçüleri, USB fiş yolunu, tuş hareketini, kadranın dönüşünü ve olası çakışmaları iki kesitle göster. Kendi seçtiğin toleransları belirt. Montajı `kumanda.step` olarak dışa aktar, yeniden aç ve ölç. Kaynak dosyaların üzerine yazma.

## Yayında ölçülecek noktalar

Milimetre kullan. Z = 0 masa yüzeyi, +Y arka taraf, +Z yukarı. Aşağıdaki koordinatlar yalnızca `referans.step` içindir. Kaynak dosyaların kendi orijinleri farklı.

| Bileşen | Referans | Tasarım kontrolü |
|---|---|---|
| 3 × Cherry MX Plate | Merkezler X = −34,05 / −15 / 4,05, Y = −14. Omuz Z = 15. | 19,05 adımı ve plaka oturma yüzünü koru. Tırnakların altını serbest bırak. |
| QT Py RP2040 | Kart 17,78 × 20,701 × 1,57. Alt yüz Z = 5. | Kart altındaki devreler Z = 3,9’a iner. Çevre desteği veya kızak kullan. |
| USB-C | Ağız merkezi (−15 / 27,5 / 8,165), yön +Y. | Yalnızca soketi sığdırmak yetmez. Kablo fişinin plastik gövdesine de yol bırak. |
| Enkoder kartı | 25,4 × 25,4 × 1,57. Alt yüz Z = 6,43. | Dört Ø2,5 delik. X = 19,84 veya 40,16 ile Y = −9,16 veya 11,16 birleşimleri. |
| Enkoder mili | Eksen (30 / 1), Ø6. D yüzü Z = 22,9…29,4. | Düz yüz eksenden 1,5 mm uzakta, dış normali (+1, −1, 0) yönünde. Kadran eteği gövdeye sürtmesin. |

**Darboğaz** — Enkoder kartının iki STEMMA QT soketi alt yüzde. En alçak noktaları Z = 3,47. Tabanı kalınlaştırınca sol soketin önündeki kablo yolunu kapatmak kolay. Kesiti Y = 1 düzleminde al. İkinci kesiti X = −15’te alarak orta tuş ile arka USB-C ağzını birlikte göster.

## Prova akışı

1. **Oku** — Önce yalnızca üç özgün STEP’i göster. Enkoder milinin kaynak dosyada aşağı baktığını fark ettir. Hızlı geçiş için `referans.step` hazır.
2. **Yerleştir** — Bir anahtarı 19,05 mm adımla çoğalt. Kablo, montaj deliği ve fiş için kalması gereken boşluğu işaretle.
3. **Tasarla** — Üst plakayı, alt kabuğu, tuş başlıklarını ve kadranı ayrı ayrı geliştir. Zaman daralırsa ilk hedef iki parçalı kasa ve USB açıklığı.
4. **Doğrula** — Kadranı bir tam tur döndür. Tuş basma payını seçilen bileşenin teknik resmine göre kontrol et. Geometrik çakışmaları ve montaj sırasını raporla. Dışa aktarılan dosyanın ölçülerini tekrar oku.

**İzleyici sorusu** — USB boşluğunu soket gövdesi kadar açarsak kablo takılabilir mi?

## Hazır referansın kapsamı

Beş yerleşik bileşende 139 geçerli, kapalı katı var. Yerleşim 84,55 × 49,30 × 25,93 mm. On bileşen çifti içinde en küçük sınır kutusu aralığı 3,45 mm. Kartların kendi iç detayları ve gerçek konnektör boşlukları bu aralık testinin kapsamı dışında. Büyük montajı açmak zaman alırsa [şeffaf önizlemeyi](referans.png) göster.

İçerik mekanik çalışma içindir. Kasa, tuş başlıkları, kadran, kablolar ve bağlantı elemanlarını katılımcı tasarlar. Elektronik bağlantı, yazılım, fiziksel baskı ve çalışma ömrü denenmedi. 100 × 58 × 34 mm sınırı bu alıştırmanın tasarım hedefidir.

[Kaynak ve lisanslar](KAYNAKLAR.md) · [Ölçüm raporu](kontrol.json) · [Montaj](referans.step)
