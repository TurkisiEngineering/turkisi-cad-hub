# Montaj sırası ve üretim notları · CAD kumandası

Ölçüler modelden alındı. "Öneri" yazan ayarlar bu projede denenmedi.

## Montaj sırası

1. Dört M3×5,7 ısıl inserti üst plakanın alt yüzündeki kulelere bas. Kule yüzünden taşırma.
2. Üç MX anahtarı plakaya üstten tak. Tırnaklar 1,45 mm'lik yerel kalınlığa oturur.
3. Anahtarların birer bacağını tek GND teliyle zincirle. Kalan bacaklardan üç sinyal teli çıkar. Toplam dört tel QT Py'ye gider. Yaklaşık 100 mm tel öneridir, denenmedi.
4. Telleri QT Py'ye lehimle. Lehim tepesi en çok 0,5 mm olsun. GND, 5V kenarında USB'den ikinci deliktir; pin adlarını kartın üstünden doğrula. Sinyal pinleri yazılımla seçilir.
5. Plakayı gövdenin yanına ters yatır. QT Py'yi yaklaşık 14° eğerek USB-C ucundan arka açıklığa sok, sonra yatır. Düz indirirsen gövdeye çarpar.
6. Enkoder kartını dikey indir ve dört M2×5 vidayla sabitle. Vidalar plastiğe diş açar, fazla sıkma.
7. STEMMA QT kablosunun fişlerini önce soketlere tak, sonra telleri kanala yatır. 50 mm kablo yeter.
8. USB'yi tak, yazılımı yükle; üç tuşu, dönmeyi ve basmayı dene. Kapak kapanınca BOOT ve RESET düğmelerine erişilmez.
9. Üst plakayı dikey indir. İki yastık QT Py'yi USB-C kabuğunun ve STEMMA soketinin üstünden 0,15 mm boşlukla tutar. Tıkırtı olursa yastıklara ince köpük yapıştır.
10. Alttan dört M3×8 vidayı sık.
11. Vurgu halkasını üç noktadan ince çift taraflı bantla ya da az yapıştırıcıyla tuttur.
12. Kadranı D düzü hizalı olarak mile oturt. M3×5 setskuru arka soldaki delikten sık. Setskur milin yuvarlak yüzüne basar ve milin düzünü deliğin düzüne yaslar.
13. Üç kapağı MX millerine bastır: solda izometrik, ortada kesit, sağda ekrana sığdır. Yuvadaki ince çıkıntılar sıkılığı sağlar.
14. Dört kaymaz ayağı yuvalarına yapıştır. Vidaları kapatmazlar.

## Sökme

Setskuru gevşet, kadranı yukarı çek, sonra dört M3 vidayı sök ve plakayı kaldır. Kadran takılıyken plaka çıkmaz. Plaka dört telle QT Py'ye bağlı kalır.

## Üretim notları

| parça | yöntem önerisi | baskı yönü | dikkat |
|---|---|---|---|
| Alt gövde | FDM, PETG veya ASA, 0,2 mm katman, 4 duvar | taban tablada | USB açıklığı 13,2 mm köprü; gölge kanalı ve vida başı yuvalarının tavanı desteksiz, hafif sarkma olabilir |
| Üst plaka | FDM, PETG veya ASA | üst yüz tablada | yazı ve şerit yuvaları ilk katmanlarda; insert kuleleri yukarı bakar |
| Tuş kapakları | SLA reçine | üst yüz tablada, SLA'da eğik ve destekli | MJF bu boşluklarla uygun değil; simge çizgileri 0,8 mm, FDM için ince |
| Kadran | SLA, FDM veya alüminyum torna ve freze | üst yüz tablada | D delik Ø6,2, düz 1,6; önce deneme halkası bas |
| Vurgu halkası | FDM, turuncu PETG | üst yüz tablada | 1,2 mm ince flanş |

STL dosyaları önerilen baskı yönünde, Z=0 üstünde hazırdır. Yazı ve simgeler oyuk olarak basılır; ikinci renkle ya da akrilik boyayla doldurulur.

### Önce deneme parçası bas

- MX yuvası 14,15 × 14,15 mm, kalınlık 1,45 mm: üç yuvadan önce tek yuvalı küçük plaka.
- Artı yuvası ve sıkma çıkıntıları: kapak elle girmeli, ters çevrilince düşmemeli, mili çıkarmamalı.
- D delik ve setskur dişi.
- Ø4,0 insert deliği ve Ø1,6 M2 kılavuz deliği.

Yazıcının ölçtüğün sapmasını `a_mx`, `h_sikma`, `b_mil`, `b_plaka` parametrelerine gir; model kendini yeniler.
