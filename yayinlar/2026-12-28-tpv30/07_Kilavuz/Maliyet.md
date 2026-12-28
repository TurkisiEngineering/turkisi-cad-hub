# MİHENK 30 · Bütçe ve satın alma / C

28 Aralık 2026 · EUR · Türkiye’de yerel imalat ve kısa mesafe teslim kabulü. KDV hariç. Bu hesap iç maliyet planlamasına yöneliktir. Teklif ve satış fiyatı ayrıca alınmalıdır.

| Maliyet paketi | Tek prototip | İlk 10 toplam | Prototipten sonra ek 10 |
|---|---:|---:|---:|
| Sıcak grup | 6 113,00 | 46 216,50 | 46 216,50 |
| Tahrik | 2 750,47 | 23 198,47 | 23 198,47 |
| Besleme | 1 795,00 | 15 230,00 | 15 230,00 |
| Kurutma | 6 505,00 | 58 625,50 | 58 625,50 |
| Isı ve ölçüm | 4 450,00 | 40 050,00 | 40 050,00 |
| Hava dağıtımı | 2 910,00 | 24 952,00 | 24 952,00 |
| Gövde | 3 540,00 | 26 576,00 | 26 576,00 |
| Otomasyon | 9 990,88 | 89 860,36 | 89 860,36 |
| İşçilik | 4 288,00 | 33 244,00 | 33 244,00 |
| Kabul | 2 785,00 | 24 607,00 | 24 607,00 |
| Lojistik | 2 140,00 | 17 400,00 | 17 400,00 |
| Yedek | 650,00 | 5 850,00 | 5 850,00 |
| Tek sefer | 20 796,00 | 20 796,00 | 0,00 |
| Baz maliyet | 68 713,35 | 426 605,83 | 405 809,83 |
| Risk rezervi %20 | 13 742,67 | 85 321,17 | 81 161,97 |
| Plan bütçesi | 82 456,02 | 511 926,99 | 486 971,79 |
| Plan / makine | 82 456,02 | 51 192,70 | 48 697,18 |
| Düşük senaryo | 58 406,35 | 362 614,95 | 344 938,35 |
| Yüksek senaryo | 96 198,69 | 597 248,16 | 568 133,76 |

## Rev C · Kurutma ve ortak hava dağıtımı

324 CAD kaydı tekil bütçe paketlerine bağlanır. F26–34 kaldırıldı. Eski ayrı huniye ve üç ayrı fana alım bedeli ayrılmadı. Y1–5 kolon, ayak ve adaptör köprüsü, Y6–18 [motan LUXOR CA S 60](https://www.motan.com/fileadmin/data/products/pdf/drying/luxor-ca-s/tr_LUXOR-CA-S.pdf#page=11) takım zarfıdır. 4.950 EUR kurutucu payı fiyat teklifi bekleyen varsayımdır. 60 L hazne, kontrol ve şartlandırma bu pakette sayılır. Vakumlu besleyici ile kompresör, Y12 dolum adaptörünün kapsamına girmez. Yağsız ve susuz 5–7 bar tesis beslemesi gereklidir. TPV nemi ve gerçek kuruma süresiyle kabul edilmelidir.

V4, [ebm-papst R3G190-RG07-01](https://www.fansco.com/datasheets/ebmpapst/R3G190-RG07-01.pdf#page=5) motor ve çark takımını temsil eder. Tek fan için 435 EUR bütçe varsayımı kullanıldı. V3 özel gövde bedeli nozul, emiş ızgarası ve ayaklarla ayrı paketlenir. V1–2 ortak dağıtıcı ve dirsektir. Z1_Fan…Z3_Fan kimlikleri bu revizyonda 24 V klape sürücüsüdür. Her branşın konum ve debi ölçümü klape paketine dahildir. Ortak basınç vericisi sadece bir kez sayılır. K414–417 genişletme ve Q4/Q5 güç kolları için ek bütçe, [otomasyon taslağı](../06_Otomasyon/Elektrik.md) kapsamındadır. [Kurulu fanın 200 m³/h ve 450 Pa hedefi](../02_Hesap/TekFan.md) test edilecektir.

## Kapsam ve hesap yöntemi

[Ayrıntılı bütçe](Maliyet.csv) ve [CAD eşlemesi](CAD_maliyet_esleme.csv) birlikte okunur. Montajdaki her parça tek bütçe satırına bağlanır. Satırlar parça adediyle tekrar çarpılmaz. Örneğin motor kapağı ve rakorlar D01 motorunun fiyatına dahildir. CAD’deki görsel katmanlar satın alma kalemi oluşturmaz. Standart bağlantılar ve temel yüzey işlemleri ilgili imalat paketine dahildir. İmalatçı CNC saatleri ile malzeme fiyatları paket kabul edilmiştir. İşçilik bölümü entegrasyon içindir. Ek 10 senaryosunda, ilk makinenin tasarımları ve aparatlar uygun durumda yeniden kullanılır.

1. [maliyet.py](maliyet.py) dosyasındaki her satırda miktar × net birim fiyat tek makine maliyetini verir. On adet birlikte siparişte aynı bedel × seri katsayısı × 10 hesaplanır. Tek seferlik işler ilk partide yalnız bir kez alınır. Ek on adet için ilk mühendislik gideri yeniden alınmaz. Katsayılar tahmini programlama, kurulum ve sipariş ölçeği etkisini içerir. İskonto alınmadığında katsayıyı 1 yapın.
2. Tekliflerin büyük bölümü gelmediği için bazın %85 ve %140 düzeyleri duyarlılık sınırı olarak gösterildi. Bunlar istatistiksel güven aralığı değildir. %20 risk rezervi baz bütçeye eklenir. Yüksek senaryoya ikinci kez eklenmez. Öncelikle uzun delik ve nitrürleme, sensör sertifikaları, özel redüktör girişi, emniyet ağı ve otomasyon kodları için yazılı fiyat istenmelidir.
3. Fiyat izleri [R16](../01_Arastirma/R16.md) ve [R28](../01_Arastirma/R28.md) kaynaklarındadır. [Motor](https://www.seva-tec.de/en/products/three-phase-motor-mx3-100l-3-kw-4-pole-b5), [PLC](https://deinschaltschrank.de/siemens-spscpu-6es7214-1ag40-0xb0), [panel](https://deinschaltschrank.de/siemens-hmitouchpanel-6av2123-3gb32-0aw0), [sürücü](https://deinschaltschrank.de/siemens-frequenzumrichter-6sl3210-1ke18-8af1) fiyatları ayrıca incelendi. R28, [baskı yatağı](https://de.rubix.com/de/axial-rillenkugellager/p-G1321012428) için karşılaştırma sunar. Beş referansın net toplamı 2.273,35 EUR. Diğer rakamlar mühendisin bütçe varsayımlarıdır. Piyasa fiyatları ve teslim tarihleri henüz teyit edilmedi.

## Tedarik kararları

Önce sıcak basınç sınırı, disk kapasitesi, mil desteği, dişler ve FAT yöntemi kapatılmalı. Ardından vida ve kovan eşlenmiş takım olarak sertifika, ölçü haritası ve sertlik kuponuyla sipariş edilmeli. Redüktörün oran ve eksen farkı, göbeklerin kaması, pano yerleşimi ve yazılım sürümü yazılı teyit edilmeli. Çizim dışındaki ek besleme aktüatörü, sıcaklık koruması, güç korumaları ve özellikle Z2 ve Z3 için 500/750 W ısı atımı şartlı soğutucu bedeli ayrıldı. Bu paylar tasarım ve performans onayı sağlamaz. Yedekler işletmeye hazır bir paket içindir. Kritik yedek vida, kovan ve yedek sensörler dahil değildir.

## Enerji ve hariç tutulanlar

[Isıl simülasyondaki](../02_Hesap/Isil.md) önceki 2,81 kW örnek sürekli çekiş ve varsayımsal 0,18 EUR/kWh ile 7 kg/sa için yaklaşık 0,072 EUR/kg karşılık bulunur. Rev C toplamı için eski fan tüketimini çıkarıp tek EC fanın, klapelerin ve kurutucunun ölçülen girişlerini ekleyin. Her ek 1 kW ortalama elektrik 0,0257 EUR/kg artırır. Tesis havası maliyeti, aynı referans koşullarına çevrilmiş tüketim ile tesisin EUR/m³ tarifesi çarpılıp 7 kg/sa değerine bölünerek ayrıca eklenir. Kurutucu proses havası debisinin referans koşulları üreticiden teyit edilmelidir. Kabul satırındaki 100 kWh tahmini deneme enerjisi kompresörü kapsamaz. Tesis havası deneme bütçesi ayrıca 45 EUR’dur. Laboratuvar ve test düzenekleri için tesis imkânlarının kullanılabildiği varsayılır.

Vakumlu yükleyici, kompresör ve merkezi kuru hava altyapısı, kapalı devre soğutma ünitesi, havalandırma ve tesis tadilatı, çekici, havuz, kesici, finansman, gümrük vergileri, yeni geliştirme lisansları, tam sertifikasyon kampanyası, yeniden tasarım ve ticari kâr ayrıca değerlendirilir. SAT bir yerel ziyaret varsayar. Kapsam ve vergi rejimi sözleşme aşamasında netleştirilmelidir.
