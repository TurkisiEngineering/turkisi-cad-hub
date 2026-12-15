# Bilet gişesi · Ön tasarım R1

15 Aralık 2026 · Tek gişe modeli · İki gişelik proje

İlk inceleme için [ölçülü paftayı](bilet-gisesi-r1-drawing.pdf) açın. [Etkileşimli modelde](bilet-gisesi-r1-incele.html) sürükleyerek yön değiştirin. Bir parçayı seçtiğinizde X, Y ve Z boyları görünür. Afiş alanı ve perde notu için seçimi sıfırlayıp **Sağ** ve **Giriş** görünümlerine geçin. İnceleme dosyası çevrimdışı çalışır.

## Tek gişenin ölçüleri

| Özellik | SolidCraft ölçümü (mm) | Kaynak veya karar |
|---|---:|---|
| Ana gövde · en × derinlik × toplam yükseklik | 2438,4 × 1219,2 × 2438,4 | 8′ × 4′ × 8′ |
| Toplam dış sınır · en × derinlik × yükseklik | 2438,4 × 1371,6 × 2438,4 | Alınlık 4′ 6″ derinliğinde |
| Servis penceresi · net en × yükseklik | 2095,5 × 1016 | 6′ 10½″ × 3′ 4″ |
| Banko üst kotu ve derinliği | 1016 ve 457,2 | Üst kot 3′ 4″, ön çıkma 3″ |
| İç raf · derinlik ve net boşluk | 363 ve 180 | Ön bölümle hizalı, orta destekli |
| Giriş · net en × yükseklik | 838,2 × 2014 | 2′ 9″ genişlik, döşeme üstünden alınlık altına |
| Taban derinliği | 1276,35 | 4′ gövdeye 2¼″ arka panel ve kayıt eklendi |

Ön sol alt köşe referanstır. X sağa, Y arkaya, Z yukarı ilerler. Ana gövde ön yüzü Y = 0, arka panelin iç yüzü Y = 1219,2 mm'dir. Banko ve alınlık önde Y = −76,2 mm'ye ulaşır. Arka kayıtlar Y = 1276,35 mm'de, alınlık Y = 1295,4 mm'de biter.

Ön dikmelerin her biri 6″ genişliğindedir. Pencere ve dikmelerden sonra kalan 1½″, iki yanda 19,05 mm bitiş payı olarak ayrıldı. Ölçüsü verilmemiş ahşap panellerde 18 mm ders nominali kullanıldı. [Kaynak karşılaştırması](OLCU_KARARLARI.md) bu seçimleri gösterir.

## Dosyalar

- [SolidCraft kaynağı](bilet-gisesi-r1.sc) düzenlenebilir 53 katı içerir. Kullanıcı parametrelerinden `entry_right` önden bakıldığında 0 ile sol, 1 ile sağ girişi seçer. R1 soldan girişlidir. Değişiklikleri ayrı bir kopyaya kaydedin. Sabit PDF, STEP ve inceleme dosyası R1'i gösterir.
- [STEP](bilet-gisesi-r1.step) tek gişenin ayrık katılarını AP242 biçiminde içerir. Katı adları STEP içinde kayıtlıdır. build123d 0.14.0 katıları açtığında isim alanlarını boş döndürdü. [Eşleştirme tablosu](kontrol/STEP_ESLESTIRME.md) her parçayı konumu ve boyutları ile tanımlar. Özellik geçmişi ve kullanıcı parametreleri SolidCraft kaynağındadır.
- [Parça listesi](PARCA_LISTESI.md) ve [CSV](bilet-gisesi-r1-adet.csv) tek gişede 53, iki gişede 106 parçayı kapsar. Boylar montaj eksenlerine göredir.
- [Görünüşler](VIEWS.md) ön, kapalı sağ yan, giriş, arka, üst ve izometrik bakışları gösterir. [Giriş karşılaştırması](views/bilet-gisesi-r1-yonler.png) ve [stüdyo görseli](views/bilet-gisesi-r1-sunum.png) yerleşimi anlatır. Renkler sunum içindir.
- [Yeniden üretim betiğini](yeniden-uretim/bilet-gisesi-r1.py) yanındaki `nominals.json` ile birlikte kullanın. SolidCraft CLI 0.59.0 ve Python 3.12 bulunan bir ortamda `python -X utf8 bilet-gisesi-r1.py` komutu yeni bir çalışma klasörü oluşturur.

## Ölçüm özeti

Bir gişede 53 geçerli katı ölçüldü. 1378 parça çiftinde hacimsel çakışma bulunmadı. 171 yüz teması parçaları tek grupta birleştiriyor. Servis penceresi ve giriş açık. İki ayrı ölçümde [205 kontrolün tamamı](kontrol/OLCUMLER.md) geçti. Ders ölçütleri, boy ve konumlarda ±0,10 mm, toplam hacimde ±%0,5 ve adette sıfır farktır. Geçerli parça sayısı D35 satırında 53, tüm parçaların geçerlilik göstergesi V5 satırında 1 olarak kayıtlıdır.

[Pafta kontrolü](kontrol/PAFTA_KONTROLU.md), ölçülerin modelle karşılaştırıldığı 199 satırı içerir.

## Ön onayda değerlendirilecekler

Girişin yeri, bankonun ve rafın kullanım yüksekliği, malzeme görünümü ve 27″ × 40″ afiş yerleşimi değerlendirilmelidir. Afiş ve perde çizim üzerinde işaretlendi. Bağlantı donanımı, perde askısı ve baskı malzemeleri parça sayılarına dahil edilmedi.

İki gişe yerleştirilirken her birinin dış sınırları ve girişe ulaşacak alan ayrı değerlendirilmelidir. Taban, ön ve arka kaplamalar ile tavan ortadan ayrıldı. Tek parça uzun kayıtların araç ve saha geçişlerine sığması ayrıca kontrol edilmelidir. Sökülüp yeniden kurulacak birleşimlerin donanımı, erişimi ve kullanım ömrü henüz belirlenmedi.

**İmalat ve kullanım onayı yoktur.** Gerçek levha kalınlıkları, tedarik boyları, taşıyıcılık, sabitleme, saha koşulları ve imalat toleransları doğrulanmadan üretime geçilmemelidir. Ders kontrol eşikleri imalat toleransı değildir. Kesim yerleşimi, üretim DXF'leri, takım yolları, G kodu ve montaj talimatları bu aşamanın dışındadır.
