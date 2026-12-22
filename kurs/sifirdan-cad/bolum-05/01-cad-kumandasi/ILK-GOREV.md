# Üç STEP'ten CAD kısayol kumandası

## Ajan için başlangıç metni

Sadece kaynak klasöründeki QT-Py-RP2040.step, Enkoder-5880.step ve Cherry-MX-Plate.step dosyalarını girdi al. Referans montajı veya bir çözüm dosyasını kullanma. Sol elde çalışan bir CAD kısayol kumandası tasarla. Sağ el farede kalacak. Kadran yakınlaştırma, üç tuş görünüş, kesit ve ekrana sığdırma için kullanılacak.

Önce bu parçaları tek tek ölç. Orijinleri, birimleri, mil yönünü, anahtar omzunu, kart altı bileşenlerini, fiş ve kablo yollarını bildir. Özellikle enkoder milinin montajda yukarı baktığını göster. Özgün parçaları kesme, ölçekleme veya yerlerine temsili kutular koyma.

Üç ayrı Cherry MX'i ön sıraya 19,05 mm adımla yerleştir. USB-C çıkışı arka yüzde, basmalı enkoder sağda olsun. Beş bileşeni ayrı ayrı adlandır. Yerleşimi doğrulayıp Yerlesim.step olarak kaydet. İlk ara teslim bu dosya.

En fazla 100 × 58 × 34 mm içinde alt gövde, sökülebilir üst plaka, üç tuş başlığı ve Ø6 mm D mile uyumlu kadran tasarla. Kart desteği, kablo rotası, montaj sırası ve seçtiğin toleransları göster. Kadranın bir tam dönüşü ve basma hareketleri için engel denetimi yap. Tuş strokunu ve fiş zarfını hangi veriden aldığını yaz. Eksik bilgiyi varsayım olarak işaretle.

Yeni dosyaları ayrı bir çıktı klasörüne kaydet. Kaynakları koru. Düzenlenebilir modeli, Kumanda.step montajını, iki kesiti ve isimli parça listesini ver. STEP'i yeniden aç. Dış ölçüleri, kapalı katıları, hareket açıklıklarını ve tasarlanmış temaslar dışındaki kesişimleri raporla. Üretim denenmediğinde bunu açıkça belirt.

## İlk kontrol

İlk hedef kartları ve anahtarları doğru yöne getirip ayrı parçalarla yerleştirmek. Ardından kabuğu tamamla. Yerleşimini [örnek montajla](referans.step) karşılaştır.
