# CAD kumandası · SolidWorks çözümü

[AJAN.txt](../AJAN.txt) görevinin SolidWorks 2024 ile yapılmış çözümü. Modelde yalnızca [kaynak](../kaynak/) klasöründeki üç STEP dosyası kullanıldı. Yerleşim koordinatları kursun referans yerleşimine ait [ölçüm kaydından](../kontrol.json) ve [betikten](../yerlesim.py) alındı, kaynak parçalarda ölçülerek denetlendi. `referans.png` görüldü, `referans.step` açılmadı. [Örnek çözümün](../ornek-cozum/) dış ölçüsü ve denetim yöntemi okundu, modeli açılmadı.

[Tam montaj (STEP)](Kumanda.step) · [Yalnız yerleşim (STEP)](Yerlesim.step) · [Düzenlenebilir SolidWorks dosyaları](solidworks/)

Dış ölçü **100 × 58 × 31,7 mm** (sınır 100 × 58 × 34). Tuş adımı 19,05 mm, USB-C arkada, kadran sağda. Kaynak parçalar kesilmedi, ölçeklenmedi, kutuyla temsil edilmedi.

**Üretim denenmedi.** Baskı, geçme sıkılığı, elektronik bağlantı ve yazılım sınanmadı. Aşağıdaki sonuçların hepsi CAD ölçümüdür.

![Genel görünüş](gorsel/genel.png)

## Kaynak parçalardan ölçülenler

Üç dosyanın da birimi mm. Montajda Z = 0 masa, +Y arka taraf.

| Parça | Kaynakta | Montajdaki yeri | Ölçülen |
|---|---|---|---|
| QT Py RP2040 | Kart altı Z = 0, USB-C +Y'ye bakar | Öteleme (−23,89 / 5,83 / 5) | Kart Z 5…6,57. Kart altındaki devreler Z 3,9'a iner. USB kabuğu Z 5,57…9,77 ve Y 27,5'e kadar |
| 5880 enkoder | **Mil −Z'ye bakar**, eksen (12,7 / 12,7) | X çevresinde 180°, sonra öteleme (17,3 / 13,7 / 8) | Eksen (30 / 1). Kart Z 6,43…8. Alttaki STEMMA soketleri Z 3,47'ye iner |
| Cherry MX (3 adet) | Artı +Z'ye bakar, merkez (−0,007 / −0,007), omuz Z 5,0425 | X = −34,05 / −15 / 4,05, Y = −14, omuz Z = 15 | Artının ucu Z 25,4, alt uç Z 6,8 |

**Milin yukarı baktığının kanıtı:** Kaynakta −Z yönünde olan mil, dönüşten sonra Z 22,1…29,4 arasında ve kartın üstünde. Aşağıdaki B-B kesitinde görülüyor.

![Kapak açıkken yerleşim](gorsel/ic-yerlesim.png)

## Tasarım kararları

- **QT Py:** Kart, iki yanındaki yuvaya oturur. Üst plakanın dört pimi yukarı çıkmasını önler; pim ile kart arasında 0,13 mm boşluk var.
- **USB-C:** Açıklık 14 × 8 mm, soket yerine fişin plastik gövdesine göre seçildi.
- **Enkoder:** Dört ayak ve 4 M2 × 5 vida. Üst plakadaki kubbe enkoderin gövdesini örter.
- **Kablo:** STEMMA QT kablosu enkoderin sol soketinden çıkar, iki kılavuzun arasından geçip QT Py'ye gider. Modeldeki yol yaklaşık 40 mm; 50 mm kabloda 10 mm pay kalır.
- **Üst plaka:** Yan dilleriyle ortalanır, 4 M2,5 × 8 havşa başlı vidayla bağlanır. Sökmeden önce kadranı çek.
- **Kadran:** Ø6 D mile geçer. Setskuru yok ve yuva milden 0,05 mm geniş. Milde tutması baskı sonucuna bağlı; gevşek kalırsa yuvayı küçült.

![Arka yüz ve USB-C açıklığı](gorsel/arka-usb.png)

Balon numaraları aşağıdaki parça listesine aittir.

**B-B kesiti, Y = 1**

![Y = 1 kesiti](gorsel/kesit-y-1.png)

**A-A kesiti, X = −15**

![X = −15 kesiti](gorsel/kesit-x-15.png)

**Tuş işlevleri ve kesit yerleri**

![Plan görünüşü, tuş işlevleri ve kesit yerleri](gorsel/plan.png)

## Parça listesi

| No | Parça | Adet | Malzeme |
|---:|---|---:|---|
| 1 | QT Py RP2040 | 1 | Hazır |
| 2 | 5880 enkoder kartı | 1 | Hazır |
| 3 | Cherry MX Plate: Görünüş, Kesit, Sığdır | 3 | Hazır |
| 4 | Alt Gövde (261222-001) | 1 | PETG, 25,2 g |
| 5 | Üst Plaka (261222-002) | 1 | PETG, 19,0 g |
| 6 | Tuş Başlığı (261222-003) | 3 | PETG, 1,1 g |
| 7 | Kadran (261222-004), Yakınlaştır | 1 | PETG, 5,7 g |
| 8 | M2,5 × 8 havşa başlı vida, ISO 7046-1 | 4 | Hazır |
| 9 | M2 × 5 yuvarlak başlı vida, ISO 7045 | 4 | Hazır |
| 10 | STEMMA QT kablo, 50 mm | 1 | Hazır |

Ağırlıklar %100 dolu baskıya göre hesaplandı.

## Denetim sonuçları

| Denetim | Sonuç |
|---|---|
| Tuş başlığı 2 mm ve 4 mm basılı | Başlık hiçbir parçaya çarpmıyor. 4 mm'de başlık altı ile anahtar flanşı arası 0,4 mm |
| Kadran 0,8 mm basılı | Çakışma yok, kubbeye 0,2 mm (serbestken 1,0 mm) |
| Kadran tam tur | Çakışma yok, Ø22 dönme zarfıyla denetlendi |
| Yan yana tuş başlıkları | Arada 1,05 mm |
| USB-C fiş yolu | Varsayılan 12,35 × 6,5 mm fişin yanlarında 0,8 mm, altında 0,9 mm, üstünde 0,6 mm |
| `Yerlesim.step` yeniden açıldı | 5 bileşen, 139 katı, hepsi kapalı ve geçerli. Çakışma yok |
| `Kumanda.step` yeniden açıldı | 20 bileşen, 154 katı, hepsi kapalı ve geçerli. Dış ölçü 100 × 58 × 31,7 mm |

STEP dosyaları OpenCascade ile yeniden açıldı. Kesişimler SolidWorks'te ve OpenCascade'de aynı çıktı. SolidCraft, aynı Cherry MX gövdesinin üç kopyasını kapalı katı olarak okuyamıyor.

**Kalan kesişimler (9 çift):**

| Çift | Adet | Her birinde | Neden |
|---|---:|---:|---|
| Alt gövde ve M2,5 vida | 4 | 8,68 mm³ | Diş payı, tasarlandı |
| Alt gövde ve M2 vida | 4 | 3,88 mm³ | Diş payı, tasarlandı |
| Kart soketi ve kablo ucu | 1 | 0,007 mm³ | Kablo temsili çizildi |

**Denetimin sınırları:** Kaynak Cherry modelinde sap ve kızak 4 mm inince anahtarın kendi gövdesiyle yaklaşık 16 mm³ kesişiyor (2 mm'de kesişim yok). Bu kasadan değil, özgün modelden kaynaklanıyor. Yay kaynak modelde sıkışmadığı için basılı konum denetimine girmedi. Kablo ve vidalar da o denetimde yoktu. Anahtarlardan karta giden teller modellenmedi; anahtarların altında 4,8 mm yer var.

## Verilerin kaynağı

| Değer | Kaynak |
|---|---|
| Tuş stroku 4,0 −0,4 mm | [Cherry MX1A belgesi](https://www.farnell.com/datasheets/2301173.pdf) |
| Kadran basma yolu 0,5 ± 0,3 mm | [Bourns PEC11R belgesi](https://www.farnell.com/datasheets/3449647.pdf). Modeldeki enkoderin aynı ürün olduğu varsayıldı |
| Fiş gövdesi 12,35 × 6,5 mm | **Varsayım.** Bir [forum yanıtında](https://forum.digikey.com/t/overmold-size-of-the-usb-c-male-end/70874) kumpasla ölçülen fiş 11,97 × 6,42 mm. Kendi kablonu ölç |
| Malzeme PETG, 1270 kg/m³ | **Varsayım.** Görevde malzeme verilmedi |
| Kablo Ø3 mm, boy 50 mm | **Varsayım** |

## Seçilen boşluklar

Kart yuvası 0,2 mm/kenar · artı yuva 0,05 mm/kenar · D mil 0,05 mm · enkoder boynu 0,4 mm/kenar · anahtar açıklığı 14,25 mm, plaka orada 1,5 mm. Bunlar baskı denemesi yapılmadan seçildi. Önce bir tuş başlığı ile bir kadran bas.

## Montaj sırası

1. Yazılımı karta **kapağı kapatmadan önce** yükle. Kasada BOOT ve RESET düğmelerine erişim yok.
2. Enkoder kartını dört ayağa 4 M2 × 5 ile bağla.
3. QT Py'yi USB-C arkaya bakacak biçimde yuvasına indir.
4. STEMMA QT kablosunu iki kılavuzun arasından geçirip iki sokete tak.
5. Anahtarları plakaya üstten tak, tellerini karta bağla. Tellere kapağı açacak kadar pay bırak. Kartın dört köşe deliğinde lehimi taşırma, plakanın pimleri hemen yanlarına iniyor.
6. Plakayı milin üzerinden indir, 4 M2,5 × 8 ile sık.
7. Tuş başlıklarını ve kadranı tak.

Vidalar doğrudan plastiğe diş açar. Kasa sık açılacaksa ısıl somun kullan; delikler ona göre büyütülmeli.

## Modeli düzenlemek

SolidWorks 2024 gerekir. `solidworks` klasörünü alt klasörüyle birlikte indir ve `261222-005 CAD Kumandası.SLDASM` dosyasını aç. Unsurlar ve ölçüler Türkçe adlandırıldı.

| Ölçü | Nerede | Etkisi |
|---|---|---|
| `KasaBoyu`, `KasaEni` | Alt gövde ve üst plaka, ayrı ayrı | Duvar 2,25 mm kalır, köşe direkleri ve vida delikleri köşeyi izler |
| `TusAdimi`, `TusSayisi` | Üst plaka | Tuş açıklıkları birlikte gider |
| `KubbeX`, `KubbeY` | Üst plaka | Enkoder boşlukları kubbeyi izler |
| `FisEni`, `FisYuksekligi` | Alt gövde | USB-C açıklığı. Üst sınırı plaka belirler: 7,6 mm'den yüksek fiş için üst plaka da değişmeli |
| `KadranYuksekligi` | Kadran | Toplam yükseklik |

Kart, enkoder ve anahtarlar montajda sabit konumda. Yerlerini etkileyen bir ölçü değişirse onları elle taşı ve çakışma denetimini yinele.

## Kaynak ve lisans

Montaj, Adafruit (MIT) ve KiSwitch (MIT veya CC BY-SA 4.0) modellerini içerir. Geometrileri değiştirilmedi, SolidWorks biçimine çevrildi. Sürümler ve lisans metinleri: [KAYNAKLAR.md](../KAYNAKLAR.md) · [kaynak klasörü](../kaynak/).
