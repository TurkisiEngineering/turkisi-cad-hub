# DESIGN_SPEC · bilet-gisesi · r1 · SolidCraft

15 Aralık 2026 · Tasarım şartnamesi · spec-writer · [İstek ve oturum kararı](REQUEST.md)

## 1 · Amaç ve bağlam

Etkinliklerde kullanılacak modüler ahşap gişe için ilk tasarım önerisi. Buradaki tüm sayılar tasarım hedefi veya bağımsız ön hesaptır. Ölçümler, model oluşturulduktan sonra ayrı raporlara yazılacak. Bir gişe modellenir. Proje miktarı iki gişedir.

### Kaynak karşılaştırması

| Kaynak | Kapsam | Ölçü | Yorum |
|---|---|---|---|
| K · [Konsept](girdi/02-sartname/01-konsept.pdf) | Ana gövde ve proje adedi | 8′ × 4′ × 8′, miktar 2 | Genişlik ve toplam yükseklik 2438.4 mm. 1219.2 mm gövde derinliği ön yüzden arka kaplamanın iç yüzüne kadar. |
| P · [Perspektif](girdi/03-referans/03-perspektif.jpg) | Üst alınlığın dış sınırı | 4′6″ = 1371.6 mm | Fark 152.4 mm. Önde ve arkada 76.2 mm taşma. |
| Y · [Yan](girdi/03-referans/02-yan.jpg) | Girişin ön ve arka sınırları | 1′3″ + 2′9″ = 15″ + 33″ = 48″ | 381 mm ön dolu kesim ve 838.2 mm net giriş, gövde derinliğini tamamlar. |
| Y · [Yan](girdi/03-referans/02-yan.jpg) | Farklı referans yüzleri | 2¼″ = 57.15 mm ve 3″ = 76.2 mm | İlk ölçü arka panel ile takviyenin toplamı. İkincisi ön yüzden banko ucuna kadar. 48″ + 2¼″ + 3″ = 53¼″, alınlığın arka ucuna ¾″ kalır. |
| Ö · [Ön](girdi/03-referans/01-on.jpg) | Ön genişlik | 6″ + 6′10½″ + 6″ = 94½″ | 96″ − 94½″ = 1½″. Yan başına ¾″ = 19.05 mm bitiş. Tam zincir 19.05 + 152.4 + 2095.5 + 152.4 + 19.05 = 2438.4 mm. |
| Ö · Ön | Yükseklikler | 3′4″ + 3′4″ + 1′4″ = 8′ | Banko üstü 1016, net açıklık 1016, alınlık 406.4 mm. Alınlık altı 2032 mm. |
| G · [Giriş](girdi/03-referans/04-giris.jpg) ve A · [Arka](girdi/03-referans/05-arka.jpg) | Raf, taşıyıcı düzeni, üst çevre | Dört arka göz, iki ara sıra ve alt sıra, iki üst kayıt | Geometrik düzen örnekten, bildirilmeyen kesitler ve kotlar aşağıdaki T kararlarından. |
| D · [Ders kararları](girdi/04-ders/kapsam.md) | Ön onay, tolerans ve pafta | 18 mm, 27″ × 40″, A2, 1:20 | 18 mm ölçüsüz düz panel nominali. 19.05 mm ön bitişler ayrı tutulur. Afiş ve perde pafta gösterimidir. |

Ö, Y, P, G ve A aynı [örnek paftanın](girdi/02-sartname/02-teslim-ornegi.pdf) beş okumasıdır. Çizim üzerinde yazılı değerler kullanılır. Piksel veya baskı boyundan ölçü türetilmez. [İlan](girdi/01-ilan/ilan.md) proje bağlamı sağlar.

## 2 · Gereksinimler

| id | gereksinim | nasıl kontrol edilir | kaynak |
|---|---|---|---|
| R1 | Bir adet düzenlenebilir SolidCraft gişesi, Türkçe açıklamalar, mm ve kaynak ft/inç karşılıkları, tek ve çift gişe adetleri | bilet-gisesi-r1.sc ve yeniden üretim betiği bilet-gisesi-r1.py dosyalarını, parametre değişimini ve geri dönüşü denetle. P01–P53 ile tek gişe 53, iki gişe 106 parça. | İstek, oturum kararı, K |
| R2 | Ön sol referans, ana gövde ve dış sınırlar, eşit alınlık taşmaları, sınırı aşmayan banko ve arka paket | D1–D9, D27, V2–V4 ve Y kesitindeki ön, arka referanslar | K, P, Y, D |
| R3 | Pencere, ön dikmeler, ayrı bitişler, banko ve alınlık yükseklik zinciri | D13–D21, D28–D29, D38 ve P03–P04, P15–P20 yerleşimi | Ö, D |
| R4 | Önden sol giriş, kapalı sağ ve kapalı arka yüz, aynalanabilir yön | D10–D12, D37, P05–P06, P09–P10. Deneme kopyasında entry_right değerini 1 yap, giriş ile kapalı yüzün yer değiştirdiğini ve açıklığı denetle. Kaynakta 0 korunur. | K, Y, G, D |
| R5 | Taban, banko, raf ve orta destekler ayrık parçalar, ölçüsüz düz paneller 18 mm | D22–D26. P01–P20 eksen sınırlarını ve alın temaslarını denetle. Ön bitişlerin genişliği 19.05 mm. | G, Ö, D, T1–T4 |
| R6 | Arka dört göz, beş dikme, alt ve iki ara kayıt sırası, iki üst enine kayıt, çevre kuşakları | D30–D34, P21–P53. Kesitlerde dikme ve kayıtların panele oturmasını ve kuşakların dönüşlerini denetle. | A, P, T5–T6 |
| R7 | Tüm katılar ayrı, geçerli ve yerinde. Açıklıklar boş, yüzler temaslı, pozitif ortak hacim yok | D35–D199, V0–V5. Her parçanın altı eksenel düz yüzünü, uçlarını, boylarını ve hacmini incele. Tüm çiftleri ve iki net boşluğu denetle. | D, §4–5 |
| R8 | Markasız ön, kapalı yan, arka, giriş ve izometrik görünüşler. Perde notu ve boş afiş alanı | Görselleri ve paftayı aç. Solda perde notu, sağda Y=266.7..952.5 ve Z=1016..2032 mm dikdörtgeni ara. 27″ × 40″ karşılığı 685.8 × 1016 mm. Boyutları 1:20 paftada 34.29 × 50.8 mm. Bu işaretler katı sayısına girmez. | K, D, İstek |
| R9 | Kontrol için tek STEP, ayrık katılar ve ölçülü ön onay PDF’si | STEP başlığında AP214 veya AP242, build123d içinde yeniden ölçüm. Adet farkı 0, hacim ±0.1%, uçlar ve seçilmiş boyutlar kaynağa göre ±0.01 mm. PDF yatay A2, birinci açı simgesi, 1:20, malzeme, tarih, r1 ve “Türkişi CAD · Ön tasarım” anteti. D ölçülerini ve koordinat ekini modelle karşılaştır. | D, İstek |
| R10 | Ön onay sınırları, kaynağın korunması ve bağımsız inceleme | Karşılaştırma, giriş yönü, ölçü kararları, yerleşim, taşıma, yeniden kurulum ve üretim öncesi açık konuları raporla. İş klasöründe bağımsız ölçümü, incelemeleri, çıktı yollarını ve son workflow.py check sonucunu denetle. Dış iletişim, üretim dosyaları ve montaj talimatı kapsam dışı. | İstek, D, ilan bağlamı |

R8 ve R9 kapsamında görsel ve dosya kontrolleri ilgili çıktılar üretildiğinde tamamlanır. Model incelemesinde bunların geometrik dayanakları aranır.

## 3 · Orijin ve eksenler

Ana gövdenin ön sol alt köşesi (0,0,0). Sağ el düzeninde +X önden bakınca sağa, +Y arkaya, +Z yukarı. Ön göz −Y, giriş gözü −X, kapalı yan gözü +X, arka göz +Y. Birim mm, 1 ft = 12 inç ve 1 inç = 25.4 mm. Taban alt yüzü Z=0. Plaka ve kayıtlar aynı montaj koordinatlarında adlandırılır.

### Tasarım kararları

Bu kesit ve birleşimler ders için seçildi. Parametreler ve hesap ifadeleri [nominal listede](nominals.json) bulunur. P kodları listede tekil parça adlarıyla eşleşir.

- **T1** Taban, ön, arka ve tavan panelleri orta düzlem X=1219.2 üzerinden ikiye bölünür. Yarım modüller taşımayı kolaylaştırmayı amaçlar. Arka ek orta dikmeyle, ön ek orta desteklerle hizalıdır. Zemin derinliği 1219.2 + 57.15 = 1276.35 mm. Takviyeler tabana basar. 18 mm zemin üst kotundan alınlık altına 2014 mm kalır.
- **T2** Ön bitişler 19.05 × 18 mm kesitlidir. Yan duvarlar bitişlerin arkasından Y=18 düzleminde başlar. Giriş tarafında 18 + 363 = 381 mm ön dolu kesim oluşur. 0 veya 1 alan entry_right, yalnız iki yan paneli X ekseninde karşı yüze taşır. Diğer parçalar ortalı veya iki yanda eş olduğundan giriş yönüne bağlı ek parçaya gerek yoktur. Giriş aynalandığında afiş ve perde işaretleri de yüz değiştirir.
- **T3** Banko ön tablası iki bitiş arasındadır. Arkasındaki iç tabla iki yan duvar arasına oturur. İç tablanın her yanda 19.05 − 18 = 1.05 mm fazlasını ön yüzde bitiş karşılar. Üst kot ortaktır. 3″ burun altında 36 mm yüksekliğinde ön kayıt vardır. İç tabla ve raf Y=18..381 ile giriş sınırında biter. Raf derinliği wing − panel − shelf_recess, geri çekme başlangıçta 0. 180 mm net raf gözü için üst kot 1016 − 18 − 180 = 818 mm. Kesintisiz rafın iki yanında ve altında orta düzlemde temas sağlamak için merkez desteği iki parçaya ayrılır.
- **T4** Dikmelerin iç kenarından geriye 90 mm dönen 18 mm paneller, ön yüze yan derinlik kazandırır. Bu dönüşler pencere netine girmez.
- **T5** Arka pakette 18 mm kaplamanın arkasında 57.15 − 18 = 39.15 mm kayıt derinliği kalır. Dikme genişliği iki panel kalınlığı kadar 36 mm seçildi. İlk ve son dikme dış yüzlere sıfır. Hatve (2438.4 − 36) / 4 = 600.6 mm. Dört eşit gözün her biri 564.6 mm. Alt sıranın tabana oturması, iki ara sıranın banko altı ve pencere bölgesine denk gelmesi için 90 mm yüksekliğinde kayıtlar ve 762 mm (30″) aralıklı ara eksenler seçildi. Ara kotlar Z=762 ve 1524.
- **T6** Alınlıkta dört adet 18 mm çevre panosu, içte alt tavan, dışta alt ve üst çevre kuşakları bulunur. Kuşaklar 54 mm yüksekliğinde, ön ve arka parçalar tam genişlikte, yanlar aralarındadır. Üstü açık modülde iki kayıt, ön ve arka panoları üç eşit aks bölümünde bağlar. Üst kayıtların kesiti 18 × 90 mm. Bu dağılım örneğin boşluk düzenini sürdürür.

## 4 · Boyut tablosu

D değerleri tek gişe içindir. Ders ölçütleri bütün doğrusal ölçüler ve iki uçlu aralıkların **her ucu** için ±0.10 mm, tüm sayımlar için tam eşitliktir. Her aralığın iki ucu yanında boyu da üst uç eksi alt uç olarak kendi parça boyuyla karşılaştırılır. Pxx.xmin gibi kısaltmalar, ilgili katının CAD'den okunan eksen sınırlarıdır. Ölçümde nominal dosyadan değer alınmaz.

### Ölçüler ve sayımlar

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D1 | Gövde genişliği | 2438.4 | ±0.10 | mm | P02.xmax − P01.xmin | `width` | K, Ö |
| D2 | Gövde derinliği | 1219.2 | ±0.10 | mm | P06.ymax − P03.ymin | `depth` | K, D |
| D3 | Toplam yükseklik | 2438.4 | ±0.10 | mm | P48.zmax − P01.zmin | `height` | K, Ö |
| D4 | Alınlık dış derinliği | 1371.6 | ±0.10 | mm | P45.ymax − P44.ymin | `crown_depth` | P, D |
| D5 | Alınlık ön taşma | 76.2 | ±0.10 | mm | P03.ymin − P44.ymin | `overhang` | P, D |
| D6 | Alınlık arka taşma | 76.2 | ±0.10 | mm | P45.ymax − P06.ymax | `overhang` | P, D |
| D7 | Banko ön çıkma | 76.2 | ±0.10 | mm | P03.ymin − P15.ymin | `projection` | Y |
| D8 | Arka kaplama ve kayıt | 57.15 | ±0.10 | mm | P21.ymax − P09.ymin | `rear_depth` | Y, T5 |
| D9 | Taban derinliği | 1276.35 | ±0.10 | mm | P01.ymax − P01.ymin | `rear_end` | K, T1 |
| D10 | Giriş ön dolu kesim | 381 | ±0.10 | mm | P05.ymax − P03.ymin | `wing` | Y, T2 |
| D11 | Giriş net genişliği | 838.2 | ±0.10 | mm | P09.ymin − P05.ymax | `depth-wing` | Y |
| D12 | Giriş net yüksekliği | 2014 | ±0.10 | mm | P46.zmin − P01.zmax | `head-panel` | G, T1 |
| D13 | Pencere net genişliği | 2095.5 | ±0.10 | mm | P18.xmin − P17.xmax | `window_w` | Ö |
| D14 | Pencere net yüksekliği | 1016 | ±0.10 | mm | P38.zmin − P15.zmax | `window_h` | Ö |
| D15 | Banko üst kotu | 1016 | ±0.10 | mm | P15.zmax | `desk_top` | Ö |
| D16 | Alınlık alt kotu | 2032 | ±0.10 | mm | P38.zmin | `head` | Ö |
| D17 | Alınlık yüksekliği | 406.4 | ±0.10 | mm | P40.zmax − P40.zmin | `height-head` | Ö |
| D18 | Ön sol bitiş | 19.05 | ±0.10 | mm | P03.xmax − P03.xmin | `finish` | Ö, D |
| D19 | Ön sağ bitiş | 19.05 | ±0.10 | mm | P04.xmax − P04.xmin | `finish` | Ö, D |
| D20 | Ön sol dikme | 152.4 | ±0.10 | mm | P17.xmax − P17.xmin | `post_w` | Ö |
| D21 | Ön sağ dikme | 152.4 | ±0.10 | mm | P18.xmax − P18.xmin | `post_w` | Ö |
| D22 | Taban kalınlığı | 18 | ±0.10 | mm | P01.zmax − P01.zmin | `panel` | D |
| D23 | Raf derinliği | 363 | ±0.10 | mm | P12.ymax − P12.ymin | `shelf_end-panel` | G, T3 |
| D24 | Raf üst kotu | 818 | ±0.10 | mm | P12.zmax | `shelf_top` | G, T3 |
| D25 | Raf net yüksekliği | 180 | ±0.10 | mm | P14.zmin − P12.zmax | `shelf_gap` | G, T3 |
| D26 | Banko toplam derinliği | 457.2 | ±0.10 | mm | P14.ymax − P15.ymin | `projection+wing` | Y, T3 |
| D27 | Arka kayıttan alınlık dışına pay | 19.05 | ±0.10 | mm | P45.ymax − P21.ymax | `overhang-rear_depth` | P, Y, T5 |
| D28 | İç tabla sol genişleme | 1.05 | ±0.10 | mm | P15.xmin − P14.xmin | `finish-panel` | T2, T3 |
| D29 | İç tabla sağ genişleme | 1.05 | ±0.10 | mm | P14.xmax − P15.xmax | `finish-panel` | T2, T3 |
| D30 | Arka dikme sayısı | 5 | 0 | adet | P21–P25 tam boy düşeyleri say | `rear_studs` | A, T5 |
| D31 | Arka göz sayısı | 4 | 0 | adet | Ardışık dikmeler arasında pozitif X aralıklarını say | `rear_bays` | A, T5 |
| D32 | Yatay arka kayıt sayısı | 12 | 0 | adet | P26–P37 her kotta dört kayıt, üç kotu topla | `rear_rails` | A, T5 |
| D33 | Çevre kuşağı parça sayısı | 8 | 0 | adet | P44–P51 alt ve üst çevrede dörder eleman say | `trim_parts` | P, A, T6 |
| D34 | Enine üst kayıt sayısı | 2 | 0 | adet | P52–P53 iç alanda Y yönlü kayıtları say | `cross_count` | A, T6 |
| D35 | Geçerli katı sayısı | 53 | 0 | adet | Her parçanın geçerlilik sorgusunu ayrı değerlendir, geçerlileri say | `valid_count` | D, V5 |
| D36 | Pozitif hacimde kesişen çiftler | 0 | 0 | adet | 1378 çiftte üç eksende de pozitif örtüşmesi olanları say | `clash_count` | D, §5 |
| D37 | Girişe giren parça sayısı | 0 | 0 | adet | Giriş boşluğuyla pozitif ortak hacmi olan katıları say | `entry_blockers` | G, D, §5 |
| D38 | Pencereye giren parça sayısı | 0 | 0 | adet | Servis boşluğuyla pozitif ortak hacmi olan katıları say | `window_blockers` | Ö, D, §5 |
| D39 | Yüz temasıyla bağlı parça grubu | 1 | 0 | adet | Pozitif alanlı yüz temasları grafiğinde bağlı bileşenleri say | `components` | D, §5 |
| D40 | Ön dikme sayısı | 2 | 0 | adet | P17 ve P18 arasında pencere bırakan iki cephe dikmesini say | `front_posts` | Ö |

### Taban ve duvarlar

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D41 | P01 · Taban sol · X | 0..1219.2 | ±0.10 | mm | P01.xmin..xmax | `0 .. half_w` | K, Y, A, T1 |
| D42 | P01 · Taban sol · Y | 0..1276.35 | ±0.10 | mm | P01.ymin..ymax | `0 .. rear_end` | K, Y, A, T1 |
| D43 | P01 · Taban sol · Z | 0..18 | ±0.10 | mm | P01.zmin..zmax | `0 .. panel` | K, Y, A, T1 |
| D44 | P02 · Taban sağ · X | 1219.2..2438.4 | ±0.10 | mm | P02.xmin..xmax | `half_w .. width` | K, Y, A, T1 |
| D45 | P02 · Taban sağ · Y | 0..1276.35 | ±0.10 | mm | P02.ymin..ymax | `0 .. rear_end` | K, Y, A, T1 |
| D46 | P02 · Taban sağ · Z | 0..18 | ±0.10 | mm | P02.zmin..zmax | `0 .. panel` | K, Y, A, T1 |
| D47 | P03 · Ön bitiş sol · X | 0..19.05 | ±0.10 | mm | P03.xmin..xmax | `0 .. finish` | Ö, D, T2 |
| D48 | P03 · Ön bitiş sol · Y | 0..18 | ±0.10 | mm | P03.ymin..ymax | `0 .. panel` | Ö, D, T2 |
| D49 | P03 · Ön bitiş sol · Z | 18..2032 | ±0.10 | mm | P03.zmin..zmax | `panel .. head` | Ö, D, T2 |
| D50 | P04 · Ön bitiş sağ · X | 2419.35..2438.4 | ±0.10 | mm | P04.xmin..xmax | `width-finish .. width` | Ö, D, T2 |
| D51 | P04 · Ön bitiş sağ · Y | 0..18 | ±0.10 | mm | P04.ymin..ymax | `0 .. panel` | Ö, D, T2 |
| D52 | P04 · Ön bitiş sağ · Z | 18..2032 | ±0.10 | mm | P04.zmin..zmax | `panel .. head` | Ö, D, T2 |
| D53 | P05 · Giriş yanı · X | 0..18 | ±0.10 | mm | P05.xmin..xmax | `entry_x .. entry_x+panel` | Y, G, D, T2 |
| D54 | P05 · Giriş yanı · Y | 18..381 | ±0.10 | mm | P05.ymin..ymax | `panel .. wing` | Y, G, D, T2 |
| D55 | P05 · Giriş yanı · Z | 18..2032 | ±0.10 | mm | P05.zmin..zmax | `panel .. head` | Y, G, D, T2 |
| D56 | P06 · Kapalı yan · X | 2420.4..2438.4 | ±0.10 | mm | P06.xmin..xmax | `closed_x .. closed_x+panel` | K, D, T2 |
| D57 | P06 · Kapalı yan · Y | 18..1219.2 | ±0.10 | mm | P06.ymin..ymax | `panel .. depth` | K, D, T2 |
| D58 | P06 · Kapalı yan · Z | 18..2032 | ±0.10 | mm | P06.zmin..zmax | `panel .. head` | K, D, T2 |
| D59 | P07 · Ön panel sol · X | 19.05..1219.2 | ±0.10 | mm | P07.xmin..xmax | `finish .. half_w` | Ö, D, T1 |
| D60 | P07 · Ön panel sol · Y | 0..18 | ±0.10 | mm | P07.ymin..ymax | `0 .. panel` | Ö, D, T1 |
| D61 | P07 · Ön panel sol · Z | 18..998 | ±0.10 | mm | P07.zmin..zmax | `panel .. desk_top-panel` | Ö, D, T1 |
| D62 | P08 · Ön panel sağ · X | 1219.2..2419.35 | ±0.10 | mm | P08.xmin..xmax | `half_w .. width-finish` | Ö, D, T1 |
| D63 | P08 · Ön panel sağ · Y | 0..18 | ±0.10 | mm | P08.ymin..ymax | `0 .. panel` | Ö, D, T1 |
| D64 | P08 · Ön panel sağ · Z | 18..998 | ±0.10 | mm | P08.zmin..zmax | `panel .. desk_top-panel` | Ö, D, T1 |
| D65 | P09 · Arka panel sol · X | 0..1219.2 | ±0.10 | mm | P09.xmin..xmax | `0 .. half_w` | Y, A, D, T1 |
| D66 | P09 · Arka panel sol · Y | 1219.2..1237.2 | ±0.10 | mm | P09.ymin..ymax | `depth .. depth+panel` | Y, A, D, T1 |
| D67 | P09 · Arka panel sol · Z | 18..2032 | ±0.10 | mm | P09.zmin..zmax | `panel .. head` | Y, A, D, T1 |
| D68 | P10 · Arka panel sağ · X | 1219.2..2438.4 | ±0.10 | mm | P10.xmin..xmax | `half_w .. width` | Y, A, D, T1 |
| D69 | P10 · Arka panel sağ · Y | 1219.2..1237.2 | ±0.10 | mm | P10.ymin..ymax | `depth .. depth+panel` | Y, A, D, T1 |
| D70 | P10 · Arka panel sağ · Z | 18..2032 | ±0.10 | mm | P10.zmin..zmax | `panel .. head` | Y, A, D, T1 |

### Banko, raf ve pencere

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D71 | P11 · Raf altı orta destek · X | 1210.2..1228.2 | ±0.10 | mm | P11.xmin..xmax | `half_w-panel/2 .. half_w+panel/2` | G, D, T3 |
| D72 | P11 · Raf altı orta destek · Y | 18..381 | ±0.10 | mm | P11.ymin..ymax | `panel .. shelf_end` | G, D, T3 |
| D73 | P11 · Raf altı orta destek · Z | 18..800 | ±0.10 | mm | P11.zmin..zmax | `panel .. shelf_top-panel` | G, D, T3 |
| D74 | P12 · Alt raf · X | 18..2420.4 | ±0.10 | mm | P12.xmin..xmax | `panel .. width-panel` | G, D, T3 |
| D75 | P12 · Alt raf · Y | 18..381 | ±0.10 | mm | P12.ymin..ymax | `panel .. shelf_end` | G, D, T3 |
| D76 | P12 · Alt raf · Z | 800..818 | ±0.10 | mm | P12.zmin..zmax | `shelf_top-panel .. shelf_top` | G, D, T3 |
| D77 | P13 · Raf üstü orta destek · X | 1210.2..1228.2 | ±0.10 | mm | P13.xmin..xmax | `half_w-panel/2 .. half_w+panel/2` | G, D, T3 |
| D78 | P13 · Raf üstü orta destek · Y | 18..381 | ±0.10 | mm | P13.ymin..ymax | `panel .. shelf_end` | G, D, T3 |
| D79 | P13 · Raf üstü orta destek · Z | 818..998 | ±0.10 | mm | P13.zmin..zmax | `shelf_top .. desk_top-panel` | G, D, T3 |
| D80 | P14 · Banko iç tabla · X | 18..2420.4 | ±0.10 | mm | P14.xmin..xmax | `panel .. width-panel` | Ö, Y, D, T3 |
| D81 | P14 · Banko iç tabla · Y | 18..381 | ±0.10 | mm | P14.ymin..ymax | `panel .. wing` | Ö, Y, D, T3 |
| D82 | P14 · Banko iç tabla · Z | 998..1016 | ±0.10 | mm | P14.zmin..zmax | `desk_top-panel .. desk_top` | Ö, Y, D, T3 |
| D83 | P15 · Banko ön tabla · X | 19.05..2419.35 | ±0.10 | mm | P15.xmin..xmax | `finish .. width-finish` | Ö, Y, D, T3 |
| D84 | P15 · Banko ön tabla · Y | -76.2..18 | ±0.10 | mm | P15.ymin..ymax | `-projection .. panel` | Ö, Y, D, T3 |
| D85 | P15 · Banko ön tabla · Z | 998..1016 | ±0.10 | mm | P15.zmin..zmax | `desk_top-panel .. desk_top` | Ö, Y, D, T3 |
| D86 | P16 · Banko ön kayıt · X | 19.05..2419.35 | ±0.10 | mm | P16.xmin..xmax | `finish .. width-finish` | Y, P, T3 |
| D87 | P16 · Banko ön kayıt · Y | -76.2..-58.2 | ±0.10 | mm | P16.ymin..ymax | `-projection .. -projection+panel` | Y, P, T3 |
| D88 | P16 · Banko ön kayıt · Z | 962..998 | ±0.10 | mm | P16.zmin..zmax | `desk_top-panel-lip_h .. desk_top-panel` | Y, P, T3 |
| D89 | P17 · Ön dikme sol · X | 19.05..171.45 | ±0.10 | mm | P17.xmin..xmax | `finish .. finish+post_w` | Ö, D |
| D90 | P17 · Ön dikme sol · Y | 0..18 | ±0.10 | mm | P17.ymin..ymax | `0 .. panel` | Ö, D |
| D91 | P17 · Ön dikme sol · Z | 1016..2032 | ±0.10 | mm | P17.zmin..zmax | `desk_top .. head` | Ö, D |
| D92 | P18 · Ön dikme sağ · X | 2266.95..2419.35 | ±0.10 | mm | P18.xmin..xmax | `width-finish-post_w .. width-finish` | Ö, D |
| D93 | P18 · Ön dikme sağ · Y | 0..18 | ±0.10 | mm | P18.ymin..ymax | `0 .. panel` | Ö, D |
| D94 | P18 · Ön dikme sağ · Z | 1016..2032 | ±0.10 | mm | P18.zmin..zmax | `desk_top .. head` | Ö, D |
| D95 | P19 · Dikme dönüşü sol · X | 153.45..171.45 | ±0.10 | mm | P19.xmin..xmax | `finish+post_w-panel .. finish+post_w` | P, G, T4 |
| D96 | P19 · Dikme dönüşü sol · Y | 18..108 | ±0.10 | mm | P19.ymin..ymax | `panel .. panel+return_depth` | P, G, T4 |
| D97 | P19 · Dikme dönüşü sol · Z | 1016..2032 | ±0.10 | mm | P19.zmin..zmax | `desk_top .. head` | P, G, T4 |
| D98 | P20 · Dikme dönüşü sağ · X | 2266.95..2284.95 | ±0.10 | mm | P20.xmin..xmax | `width-finish-post_w .. width-finish-post_w+panel` | P, G, T4 |
| D99 | P20 · Dikme dönüşü sağ · Y | 18..108 | ±0.10 | mm | P20.ymin..ymax | `panel .. panel+return_depth` | P, G, T4 |
| D100 | P20 · Dikme dönüşü sağ · Z | 1016..2032 | ±0.10 | mm | P20.zmin..zmax | `desk_top .. head` | P, G, T4 |

### Arka takviyeler

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D101 | P21 · Arka dikme 1 · X | 0..36 | ±0.10 | mm | P21.xmin..xmax | `0*rear_pitch .. 0*rear_pitch+rear_stud` | A, Y, T5 |
| D102 | P21 · Arka dikme 1 · Y | 1237.2..1276.35 | ±0.10 | mm | P21.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D103 | P21 · Arka dikme 1 · Z | 18..2032 | ±0.10 | mm | P21.zmin..zmax | `panel .. head` | A, Y, T5 |
| D104 | P22 · Arka dikme 2 · X | 600.6..636.6 | ±0.10 | mm | P22.xmin..xmax | `1*rear_pitch .. 1*rear_pitch+rear_stud` | A, Y, T5 |
| D105 | P22 · Arka dikme 2 · Y | 1237.2..1276.35 | ±0.10 | mm | P22.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D106 | P22 · Arka dikme 2 · Z | 18..2032 | ±0.10 | mm | P22.zmin..zmax | `panel .. head` | A, Y, T5 |
| D107 | P23 · Arka dikme 3 · X | 1201.2..1237.2 | ±0.10 | mm | P23.xmin..xmax | `2*rear_pitch .. 2*rear_pitch+rear_stud` | A, Y, T5 |
| D108 | P23 · Arka dikme 3 · Y | 1237.2..1276.35 | ±0.10 | mm | P23.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D109 | P23 · Arka dikme 3 · Z | 18..2032 | ±0.10 | mm | P23.zmin..zmax | `panel .. head` | A, Y, T5 |
| D110 | P24 · Arka dikme 4 · X | 1801.8..1837.8 | ±0.10 | mm | P24.xmin..xmax | `3*rear_pitch .. 3*rear_pitch+rear_stud` | A, Y, T5 |
| D111 | P24 · Arka dikme 4 · Y | 1237.2..1276.35 | ±0.10 | mm | P24.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D112 | P24 · Arka dikme 4 · Z | 18..2032 | ±0.10 | mm | P24.zmin..zmax | `panel .. head` | A, Y, T5 |
| D113 | P25 · Arka dikme 5 · X | 2402.4..2438.4 | ±0.10 | mm | P25.xmin..xmax | `4*rear_pitch .. 4*rear_pitch+rear_stud` | A, Y, T5 |
| D114 | P25 · Arka dikme 5 · Y | 1237.2..1276.35 | ±0.10 | mm | P25.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D115 | P25 · Arka dikme 5 · Z | 18..2032 | ±0.10 | mm | P25.zmin..zmax | `panel .. head` | A, Y, T5 |
| D116 | P26 · Arka alt kayıt 1 · X | 36..600.6 | ±0.10 | mm | P26.xmin..xmax | `0*rear_pitch+rear_stud .. 1*rear_pitch` | A, Y, T5 |
| D117 | P26 · Arka alt kayıt 1 · Y | 1237.2..1276.35 | ±0.10 | mm | P26.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D118 | P26 · Arka alt kayıt 1 · Z | 18..108 | ±0.10 | mm | P26.zmin..zmax | `panel .. panel+rail_h` | A, Y, T5 |
| D119 | P27 · Arka alt kayıt 2 · X | 636.6..1201.2 | ±0.10 | mm | P27.xmin..xmax | `1*rear_pitch+rear_stud .. 2*rear_pitch` | A, Y, T5 |
| D120 | P27 · Arka alt kayıt 2 · Y | 1237.2..1276.35 | ±0.10 | mm | P27.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D121 | P27 · Arka alt kayıt 2 · Z | 18..108 | ±0.10 | mm | P27.zmin..zmax | `panel .. panel+rail_h` | A, Y, T5 |
| D122 | P28 · Arka alt kayıt 3 · X | 1237.2..1801.8 | ±0.10 | mm | P28.xmin..xmax | `2*rear_pitch+rear_stud .. 3*rear_pitch` | A, Y, T5 |
| D123 | P28 · Arka alt kayıt 3 · Y | 1237.2..1276.35 | ±0.10 | mm | P28.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D124 | P28 · Arka alt kayıt 3 · Z | 18..108 | ±0.10 | mm | P28.zmin..zmax | `panel .. panel+rail_h` | A, Y, T5 |
| D125 | P29 · Arka alt kayıt 4 · X | 1837.8..2402.4 | ±0.10 | mm | P29.xmin..xmax | `3*rear_pitch+rear_stud .. 4*rear_pitch` | A, Y, T5 |
| D126 | P29 · Arka alt kayıt 4 · Y | 1237.2..1276.35 | ±0.10 | mm | P29.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D127 | P29 · Arka alt kayıt 4 · Z | 18..108 | ±0.10 | mm | P29.zmin..zmax | `panel .. panel+rail_h` | A, Y, T5 |
| D128 | P30 · Arka orta kayıt 1 · X | 36..600.6 | ±0.10 | mm | P30.xmin..xmax | `0*rear_pitch+rear_stud .. 1*rear_pitch` | A, Y, T5 |
| D129 | P30 · Arka orta kayıt 1 · Y | 1237.2..1276.35 | ±0.10 | mm | P30.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D130 | P30 · Arka orta kayıt 1 · Z | 717..807 | ±0.10 | mm | P30.zmin..zmax | `rail_step-rail_h/2 .. rail_step+rail_h/2` | A, Y, T5 |
| D131 | P31 · Arka orta kayıt 2 · X | 636.6..1201.2 | ±0.10 | mm | P31.xmin..xmax | `1*rear_pitch+rear_stud .. 2*rear_pitch` | A, Y, T5 |
| D132 | P31 · Arka orta kayıt 2 · Y | 1237.2..1276.35 | ±0.10 | mm | P31.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D133 | P31 · Arka orta kayıt 2 · Z | 717..807 | ±0.10 | mm | P31.zmin..zmax | `rail_step-rail_h/2 .. rail_step+rail_h/2` | A, Y, T5 |
| D134 | P32 · Arka orta kayıt 3 · X | 1237.2..1801.8 | ±0.10 | mm | P32.xmin..xmax | `2*rear_pitch+rear_stud .. 3*rear_pitch` | A, Y, T5 |
| D135 | P32 · Arka orta kayıt 3 · Y | 1237.2..1276.35 | ±0.10 | mm | P32.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D136 | P32 · Arka orta kayıt 3 · Z | 717..807 | ±0.10 | mm | P32.zmin..zmax | `rail_step-rail_h/2 .. rail_step+rail_h/2` | A, Y, T5 |
| D137 | P33 · Arka orta kayıt 4 · X | 1837.8..2402.4 | ±0.10 | mm | P33.xmin..xmax | `3*rear_pitch+rear_stud .. 4*rear_pitch` | A, Y, T5 |
| D138 | P33 · Arka orta kayıt 4 · Y | 1237.2..1276.35 | ±0.10 | mm | P33.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D139 | P33 · Arka orta kayıt 4 · Z | 717..807 | ±0.10 | mm | P33.zmin..zmax | `rail_step-rail_h/2 .. rail_step+rail_h/2` | A, Y, T5 |
| D140 | P34 · Arka üst kayıt 1 · X | 36..600.6 | ±0.10 | mm | P34.xmin..xmax | `0*rear_pitch+rear_stud .. 1*rear_pitch` | A, Y, T5 |
| D141 | P34 · Arka üst kayıt 1 · Y | 1237.2..1276.35 | ±0.10 | mm | P34.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D142 | P34 · Arka üst kayıt 1 · Z | 1479..1569 | ±0.10 | mm | P34.zmin..zmax | `2*rail_step-rail_h/2 .. 2*rail_step+rail_h/2` | A, Y, T5 |
| D143 | P35 · Arka üst kayıt 2 · X | 636.6..1201.2 | ±0.10 | mm | P35.xmin..xmax | `1*rear_pitch+rear_stud .. 2*rear_pitch` | A, Y, T5 |
| D144 | P35 · Arka üst kayıt 2 · Y | 1237.2..1276.35 | ±0.10 | mm | P35.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D145 | P35 · Arka üst kayıt 2 · Z | 1479..1569 | ±0.10 | mm | P35.zmin..zmax | `2*rail_step-rail_h/2 .. 2*rail_step+rail_h/2` | A, Y, T5 |
| D146 | P36 · Arka üst kayıt 3 · X | 1237.2..1801.8 | ±0.10 | mm | P36.xmin..xmax | `2*rear_pitch+rear_stud .. 3*rear_pitch` | A, Y, T5 |
| D147 | P36 · Arka üst kayıt 3 · Y | 1237.2..1276.35 | ±0.10 | mm | P36.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D148 | P36 · Arka üst kayıt 3 · Z | 1479..1569 | ±0.10 | mm | P36.zmin..zmax | `2*rail_step-rail_h/2 .. 2*rail_step+rail_h/2` | A, Y, T5 |
| D149 | P37 · Arka üst kayıt 4 · X | 1837.8..2402.4 | ±0.10 | mm | P37.xmin..xmax | `3*rear_pitch+rear_stud .. 4*rear_pitch` | A, Y, T5 |
| D150 | P37 · Arka üst kayıt 4 · Y | 1237.2..1276.35 | ±0.10 | mm | P37.ymin..ymax | `depth+panel .. rear_end` | A, Y, T5 |
| D151 | P37 · Arka üst kayıt 4 · Z | 1479..1569 | ±0.10 | mm | P37.zmin..zmax | `2*rail_step-rail_h/2 .. 2*rail_step+rail_h/2` | A, Y, T5 |

### Alınlık ve üst kayıtlar

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D152 | P38 · Tavan sol · X | 36..1219.2 | ±0.10 | mm | P38.xmin..xmax | `2*panel .. half_w` | A, G, T1, T6 |
| D153 | P38 · Tavan sol · Y | -40.2..1259.4 | ±0.10 | mm | P38.ymin..ymax | `-overhang+2*panel .. depth+overhang-2*panel` | A, G, T1, T6 |
| D154 | P38 · Tavan sol · Z | 2032..2050 | ±0.10 | mm | P38.zmin..zmax | `head .. head+panel` | A, G, T1, T6 |
| D155 | P39 · Tavan sağ · X | 1219.2..2402.4 | ±0.10 | mm | P39.xmin..xmax | `half_w .. width-2*panel` | A, G, T1, T6 |
| D156 | P39 · Tavan sağ · Y | -40.2..1259.4 | ±0.10 | mm | P39.ymin..ymax | `-overhang+2*panel .. depth+overhang-2*panel` | A, G, T1, T6 |
| D157 | P39 · Tavan sağ · Z | 2032..2050 | ±0.10 | mm | P39.zmin..zmax | `head .. head+panel` | A, G, T1, T6 |
| D158 | P40 · Alınlık ön · X | 18..2420.4 | ±0.10 | mm | P40.xmin..xmax | `panel .. width-panel` | P, A, D, T6 |
| D159 | P40 · Alınlık ön · Y | -58.2..-40.2 | ±0.10 | mm | P40.ymin..ymax | `-overhang+panel .. -overhang+2*panel` | P, A, D, T6 |
| D160 | P40 · Alınlık ön · Z | 2032..2438.4 | ±0.10 | mm | P40.zmin..zmax | `head .. height` | P, A, D, T6 |
| D161 | P41 · Alınlık arka · X | 18..2420.4 | ±0.10 | mm | P41.xmin..xmax | `panel .. width-panel` | P, A, D, T6 |
| D162 | P41 · Alınlık arka · Y | 1259.4..1277.4 | ±0.10 | mm | P41.ymin..ymax | `depth+overhang-2*panel .. depth+overhang-panel` | P, A, D, T6 |
| D163 | P41 · Alınlık arka · Z | 2032..2438.4 | ±0.10 | mm | P41.zmin..zmax | `head .. height` | P, A, D, T6 |
| D164 | P42 · Alınlık sol · X | 18..36 | ±0.10 | mm | P42.xmin..xmax | `panel .. 2*panel` | P, A, D, T6 |
| D165 | P42 · Alınlık sol · Y | -40.2..1259.4 | ±0.10 | mm | P42.ymin..ymax | `-overhang+2*panel .. depth+overhang-2*panel` | P, A, D, T6 |
| D166 | P42 · Alınlık sol · Z | 2032..2438.4 | ±0.10 | mm | P42.zmin..zmax | `head .. height` | P, A, D, T6 |
| D167 | P43 · Alınlık sağ · X | 2402.4..2420.4 | ±0.10 | mm | P43.xmin..xmax | `width-2*panel .. width-panel` | P, A, D, T6 |
| D168 | P43 · Alınlık sağ · Y | -40.2..1259.4 | ±0.10 | mm | P43.ymin..ymax | `-overhang+2*panel .. depth+overhang-2*panel` | P, A, D, T6 |
| D169 | P43 · Alınlık sağ · Z | 2032..2438.4 | ±0.10 | mm | P43.zmin..zmax | `head .. height` | P, A, D, T6 |
| D170 | P44 · Alt kuşak ön · X | 0..2438.4 | ±0.10 | mm | P44.xmin..xmax | `0 .. width` | Ö, P, A, D, T6 |
| D171 | P44 · Alt kuşak ön · Y | -76.2..-58.2 | ±0.10 | mm | P44.ymin..ymax | `-overhang .. -overhang+panel` | Ö, P, A, D, T6 |
| D172 | P44 · Alt kuşak ön · Z | 2032..2086 | ±0.10 | mm | P44.zmin..zmax | `head .. head+trim_h` | Ö, P, A, D, T6 |
| D173 | P45 · Alt kuşak arka · X | 0..2438.4 | ±0.10 | mm | P45.xmin..xmax | `0 .. width` | Ö, P, A, D, T6 |
| D174 | P45 · Alt kuşak arka · Y | 1277.4..1295.4 | ±0.10 | mm | P45.ymin..ymax | `depth+overhang-panel .. depth+overhang` | Ö, P, A, D, T6 |
| D175 | P45 · Alt kuşak arka · Z | 2032..2086 | ±0.10 | mm | P45.zmin..zmax | `head .. head+trim_h` | Ö, P, A, D, T6 |
| D176 | P46 · Alt kuşak sol · X | 0..18 | ±0.10 | mm | P46.xmin..xmax | `0 .. panel` | Ö, P, A, D, T6 |
| D177 | P46 · Alt kuşak sol · Y | -58.2..1277.4 | ±0.10 | mm | P46.ymin..ymax | `-overhang+panel .. depth+overhang-panel` | Ö, P, A, D, T6 |
| D178 | P46 · Alt kuşak sol · Z | 2032..2086 | ±0.10 | mm | P46.zmin..zmax | `head .. head+trim_h` | Ö, P, A, D, T6 |
| D179 | P47 · Alt kuşak sağ · X | 2420.4..2438.4 | ±0.10 | mm | P47.xmin..xmax | `width-panel .. width` | Ö, P, A, D, T6 |
| D180 | P47 · Alt kuşak sağ · Y | -58.2..1277.4 | ±0.10 | mm | P47.ymin..ymax | `-overhang+panel .. depth+overhang-panel` | Ö, P, A, D, T6 |
| D181 | P47 · Alt kuşak sağ · Z | 2032..2086 | ±0.10 | mm | P47.zmin..zmax | `head .. head+trim_h` | Ö, P, A, D, T6 |
| D182 | P48 · Üst kuşak ön · X | 0..2438.4 | ±0.10 | mm | P48.xmin..xmax | `0 .. width` | Ö, P, A, D, T6 |
| D183 | P48 · Üst kuşak ön · Y | -76.2..-58.2 | ±0.10 | mm | P48.ymin..ymax | `-overhang .. -overhang+panel` | Ö, P, A, D, T6 |
| D184 | P48 · Üst kuşak ön · Z | 2384.4..2438.4 | ±0.10 | mm | P48.zmin..zmax | `height-trim_h .. height` | Ö, P, A, D, T6 |
| D185 | P49 · Üst kuşak arka · X | 0..2438.4 | ±0.10 | mm | P49.xmin..xmax | `0 .. width` | Ö, P, A, D, T6 |
| D186 | P49 · Üst kuşak arka · Y | 1277.4..1295.4 | ±0.10 | mm | P49.ymin..ymax | `depth+overhang-panel .. depth+overhang` | Ö, P, A, D, T6 |
| D187 | P49 · Üst kuşak arka · Z | 2384.4..2438.4 | ±0.10 | mm | P49.zmin..zmax | `height-trim_h .. height` | Ö, P, A, D, T6 |
| D188 | P50 · Üst kuşak sol · X | 0..18 | ±0.10 | mm | P50.xmin..xmax | `0 .. panel` | Ö, P, A, D, T6 |
| D189 | P50 · Üst kuşak sol · Y | -58.2..1277.4 | ±0.10 | mm | P50.ymin..ymax | `-overhang+panel .. depth+overhang-panel` | Ö, P, A, D, T6 |
| D190 | P50 · Üst kuşak sol · Z | 2384.4..2438.4 | ±0.10 | mm | P50.zmin..zmax | `height-trim_h .. height` | Ö, P, A, D, T6 |
| D191 | P51 · Üst kuşak sağ · X | 2420.4..2438.4 | ±0.10 | mm | P51.xmin..xmax | `width-panel .. width` | Ö, P, A, D, T6 |
| D192 | P51 · Üst kuşak sağ · Y | -58.2..1277.4 | ±0.10 | mm | P51.ymin..ymax | `-overhang+panel .. depth+overhang-panel` | Ö, P, A, D, T6 |
| D193 | P51 · Üst kuşak sağ · Z | 2384.4..2438.4 | ±0.10 | mm | P51.zmin..zmax | `height-trim_h .. height` | Ö, P, A, D, T6 |
| D194 | P52 · Üst enine kayıt 1 · X | 803.8..821.8 | ±0.10 | mm | P52.xmin..xmax | `1*width/3-panel/2 .. 1*width/3+panel/2` | A, T6 |
| D195 | P52 · Üst enine kayıt 1 · Y | -40.2..1259.4 | ±0.10 | mm | P52.ymin..ymax | `-overhang+2*panel .. depth+overhang-2*panel` | A, T6 |
| D196 | P52 · Üst enine kayıt 1 · Z | 2348.4..2438.4 | ±0.10 | mm | P52.zmin..zmax | `height-cross_h .. height` | A, T6 |
| D197 | P53 · Üst enine kayıt 2 · X | 1616.6..1634.6 | ±0.10 | mm | P53.xmin..xmax | `2*width/3-panel/2 .. 2*width/3+panel/2` | A, T6 |
| D198 | P53 · Üst enine kayıt 2 · Y | -40.2..1259.4 | ±0.10 | mm | P53.ymin..ymax | `-overhang+2*panel .. depth+overhang-2*panel` | A, T6 |
| D199 | P53 · Üst enine kayıt 2 · Z | 2348.4..2438.4 | ±0.10 | mm | P53.zmin..zmax | `height-cross_h .. height` | A, T6 |

## 5 · Beklenen değerler

Bu bölümdeki boyut, adet ve hacimler modelden önce hesaplanmıştır. Bunların ölçümle karşılaştırılması doğrulama ve bağımsız inceleme aşamalarındadır.

| id | büyüklük | beklenen | tolerans | birim | nasıl ölçülür |
|---|---|---|---|---|---|
| V0 | Ayrı katı sayısı | 53 | 0 | adet | Geometri çekirdeğindeki tüm katıları say |
| V1 | Toplam malzeme hacmi | 463484472.12 | ±0.5% | mm³ | Katı hacimlerini tam duyarlılıkla topla, toplam hacim ile karşılaştır |
| V2 | Dış sınır X | 0..2438.4 | ±0.10 | mm | Gişenin X eksenindeki en küçük ve en büyük koordinatını ölç |
| V3 | Dış sınır Y | -76.2..1295.4 | ±0.10 | mm | Gişenin Y eksenindeki en küçük ve en büyük koordinatını ölç |
| V4 | Dış sınır Z | 0..2438.4 | ±0.10 | mm | Gişenin Z eksenindeki en küçük ve en büyük koordinatını ölç |
| V5 | Tüm katıların geçerlilik göstergesi | 1 | 0 | adet | Çekirdekte geçerli katılar 53/53 ise 1, aksi halde 0. Fiziksel hedef D35 = 53 geçerli katı. |

X sınırını taban ve tam genişlikteki kuşaklar verir. Ön alt kuşak ve banko ucu Y=−(1371.6 − 1219.2)/2 = −76.2 mm. Arka üst ve alt kuşaklar Y=1219.2 + 76.2 = 1295.4 mm. Taban altı Z=0 ve üst kuşak bitimi Z=1016 + 1016 + 406.4 = 2438.4 mm.

### Parça bazında hesap

Her satır bir dikdörtgen prizmadır. Parça hacmi ΔX × ΔY × ΔZ, toplam hacim tüm satırların tek gişe için toplamıdır. Boylar iki uçlu aralıklardan ayrı ayrı çıkarıldı. Hacim hesabına donanım, perde, baskı, dekoratif grafik veya birleşim talaşı eklenmedi.

| Kod | Parça | X boyu (mm) | Y boyu (mm) | Z boyu (mm) | Tek gişe (adet) | İki gişe (adet) | Tek parça hacmi (mm³) |
|---|---|---|---|---|---|---|---|
| P01 | Taban sol | 1219.2 | 1276.35 | 18 | 1 | 2 | 28010266.56 |
| P02 | Taban sağ | 1219.2 | 1276.35 | 18 | 1 | 2 | 28010266.56 |
| P03 | Ön bitiş sol | 19.05 | 18 | 2014 | 1 | 2 | 690600.6 |
| P04 | Ön bitiş sağ | 19.05 | 18 | 2014 | 1 | 2 | 690600.6 |
| P05 | Giriş yanı | 18 | 363 | 2014 | 1 | 2 | 13159476 |
| P06 | Kapalı yan | 18 | 1201.2 | 2014 | 1 | 2 | 43545902.4 |
| P07 | Ön panel sol | 1200.15 | 18 | 980 | 1 | 2 | 21170646 |
| P08 | Ön panel sağ | 1200.15 | 18 | 980 | 1 | 2 | 21170646 |
| P09 | Arka panel sol | 1219.2 | 18 | 2014 | 1 | 2 | 44198438.4 |
| P10 | Arka panel sağ | 1219.2 | 18 | 2014 | 1 | 2 | 44198438.4 |
| P11 | Raf altı orta destek | 18 | 363 | 782 | 1 | 2 | 5109588 |
| P12 | Alt raf | 2402.4 | 363 | 18 | 1 | 2 | 15697281.6 |
| P13 | Raf üstü orta destek | 18 | 363 | 180 | 1 | 2 | 1176120 |
| P14 | Banko iç tabla | 2402.4 | 363 | 18 | 1 | 2 | 15697281.6 |
| P15 | Banko ön tabla | 2400.3 | 94.2 | 18 | 1 | 2 | 4069948.68 |
| P16 | Banko ön kayıt | 2400.3 | 18 | 36 | 1 | 2 | 1555394.4 |
| P17 | Ön dikme sol | 152.4 | 18 | 1016 | 1 | 2 | 2787091.2 |
| P18 | Ön dikme sağ | 152.4 | 18 | 1016 | 1 | 2 | 2787091.2 |
| P19 | Dikme dönüşü sol | 18 | 90 | 1016 | 1 | 2 | 1645920 |
| P20 | Dikme dönüşü sağ | 18 | 90 | 1016 | 1 | 2 | 1645920 |
| P21 | Arka dikme 1 | 36 | 39.15 | 2014 | 1 | 2 | 2838531.6 |
| P22 | Arka dikme 2 | 36 | 39.15 | 2014 | 1 | 2 | 2838531.6 |
| P23 | Arka dikme 3 | 36 | 39.15 | 2014 | 1 | 2 | 2838531.6 |
| P24 | Arka dikme 4 | 36 | 39.15 | 2014 | 1 | 2 | 2838531.6 |
| P25 | Arka dikme 5 | 36 | 39.15 | 2014 | 1 | 2 | 2838531.6 |
| P26 | Arka alt kayıt 1 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P27 | Arka alt kayıt 2 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P28 | Arka alt kayıt 3 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P29 | Arka alt kayıt 4 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P30 | Arka orta kayıt 1 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P31 | Arka orta kayıt 2 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P32 | Arka orta kayıt 3 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P33 | Arka orta kayıt 4 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P34 | Arka üst kayıt 1 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P35 | Arka üst kayıt 2 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P36 | Arka üst kayıt 3 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P37 | Arka üst kayıt 4 | 564.6 | 39.15 | 90 | 1 | 2 | 1989368.1 |
| P38 | Tavan sol | 1183.2 | 1299.6 | 18 | 1 | 2 | 27678360.96 |
| P39 | Tavan sağ | 1183.2 | 1299.6 | 18 | 1 | 2 | 27678360.96 |
| P40 | Alınlık ön | 2402.4 | 18 | 406.4 | 1 | 2 | 17574036.48 |
| P41 | Alınlık arka | 2402.4 | 18 | 406.4 | 1 | 2 | 17574036.48 |
| P42 | Alınlık sol | 18 | 1299.6 | 406.4 | 1 | 2 | 9506833.92 |
| P43 | Alınlık sağ | 18 | 1299.6 | 406.4 | 1 | 2 | 9506833.92 |
| P44 | Alt kuşak ön | 2438.4 | 18 | 54 | 1 | 2 | 2370124.8 |
| P45 | Alt kuşak arka | 2438.4 | 18 | 54 | 1 | 2 | 2370124.8 |
| P46 | Alt kuşak sol | 18 | 1335.6 | 54 | 1 | 2 | 1298203.2 |
| P47 | Alt kuşak sağ | 18 | 1335.6 | 54 | 1 | 2 | 1298203.2 |
| P48 | Üst kuşak ön | 2438.4 | 18 | 54 | 1 | 2 | 2370124.8 |
| P49 | Üst kuşak arka | 2438.4 | 18 | 54 | 1 | 2 | 2370124.8 |
| P50 | Üst kuşak sol | 18 | 1335.6 | 54 | 1 | 2 | 1298203.2 |
| P51 | Üst kuşak sağ | 18 | 1335.6 | 54 | 1 | 2 | 1298203.2 |
| P52 | Üst enine kayıt 1 | 18 | 1299.6 | 90 | 1 | 2 | 2105352 |
| P53 | Üst enine kayıt 2 | 18 | 1299.6 | 90 | 1 | 2 | 2105352 |
| Σ | Bütün parçalar | — | — | — | 53 | 106 | 463484472.12 |

### Aşama toplamları

| Grup | Kodlar | Adet | Hacim (mm³) | Birikimli adet | Birikimli hacim (mm³) |
|---|---|---|---|---|---|
| Taban | P01–P02 | 2 | 56020533.12 | 2 | 56020533.12 |
| Duvar | P03–P10 | 8 | 188824748.4 | 10 | 244845281.52 |
| Banko | P11–P16 | 6 | 43305614.28 | 16 | 288150895.8 |
| Pencere | P17–P20 | 4 | 8866022.4 | 20 | 297016918.2 |
| Arka | P21–P37 | 17 | 38065075.2 | 37 | 335081993.4 |
| Alınlık | P38–P43 | 6 | 109518462.72 | 43 | 444600456.12 |
| Kuşak | P44–P51 | 8 | 14673312 | 51 | 459273768.12 |
| Üst | P52–P53 | 2 | 4210704 | 53 | 463484472.12 |

### Çakışma, temas ve açıklıklar

Her ikili için eksen başına ortak boy, iki üst sınırın küçüğünden iki alt sınırın büyüğünü çıkararak bulunur. Eksenlere paralel ve altı yüzlü dolu prizmalarda üç ortak boy da pozitifse hacim çakışması vardır. İkisi pozitif, üçüncüsü sıfırsa yüz teması vardır. Kenar veya nokta temasını yüz temasına katma. CAD kontrolünde yüzlerin konumunu ve düzlemselliğini çekirdekte sınayarak kayan nokta artığını fiziksel aralıktan ayır. Boy, hacim ve sayım kabul ölçütleri değişmez.

- Nominal aralıklarla 53 × 52 / 2 = 1378 çift kontrol edildi. Tasarım hesabında 0 pozitif hacim kesişimi ve 171 yüz teması bulunuyor. Yüz temaslarıyla tüm parçalar tek bir grupta birleşir.
- Giriş boşluğu X=0..2420.4, Y=381..1219.2, Z=18..2032 mm. Sağ yanın iç yüzüne kadar olan boşlukta 0 katı hedeflenir. Sağ giriş denemesinde X=18..2438.4 olur.
- Servis penceresi boşluğu X=171.45..2266.95, Y=−76.2..1219.2, Z=1016..2032 mm. Banko önünden arka panel iç yüzüne kadar 0 katı hedeflenir. Her iki boşlukta da sınıra oturan yüzler kabul edilir.
- Özellikle orta ekleri, rafın iki destekle temasını, bankodaki en farkının bitişlere oturmasını, takviyelerin arkaya ve alınlığın duvarlara temasını incele. Bir açıklığın kesintiye uğraması veya beklenen bir birleşimde aralık oluşması inceleme bulgusudur.

## 6 · Malzeme ve üretim

Ahşap levha ve ahşap kayıtlar öngörüldü. Levha türü, kayıt malzemesi, kütle, tasarım yükü ve imalat toleransları tanımlanmadı. Ders toleransları yalnız CAD doğrulaması içindir. Orta birleşimli panolar ile ayrık üst çevre, taşıma ve yeniden kurulum için modüler bir başlangıç sağlar. En uzun kayıtlar, saha geçişleri ve levha tedarik boyları birlikte kontrol edilmelidir. Bağlantı yerleri ve erişim payları ancak donanım seçildikten sonra kesinleşir. Bu aşama ön tasarımdır. Müşteri, imalat veya kullanım onayı içermez. Kesim yerleşimi, üretim DXF’leri, takım yolları, G kodu ve montaj talimatları kapsam dışıdır.

## 7 · İlgili bilgi kartları

Ölçüler, kontrol toleransları ve gösterim kuralları proje girdilerinden ve yukarıda işaretlenmiş ön tasarım kararlarından gelir. Bilgi kartından sayı veya üretim standardı kullanılmadı.

## 8 · Açık sorular

Ön onayın geometrisini belirlemek için açık kritik soru yoktur. Aşağıdaki kararlar üretim öncesine aittir.

| id | soru | cevap gelmezse varsayım | kritik mi |
|---|---|---|---|
| Q1 | Levha türü, tedarik boyları, gerçek kalınlıklar ve imalat toleransları nedir? | Ölçüsüz paneller için 18 mm ders nominali kalır. Malzeme siparişi ve kesim bekler. | hayır |
| Q2 | Taşıma sınırları, sökülebilir bağlantılar, yeniden kurulum ve saha koşulları nelerdir? | Parçalar ayrı tutulur. Delik, geçme veya donanım belirlenmez. | hayır |
| Q3 | Taşıyıcılık, yük durumları ve sabitleme hangi koşullara göre değerlendirilecek? | Ön tasarım kesitleri korunur. Üretim ve kullanım için ayrıca mühendislik değerlendirmesi gerekir. | hayır |
| Q4 | Perde askısı, afiş uygulaması ve görsel dosyası nasıl sağlanacak? | Perde notu ve markasız boş afiş alanı korunur. | hayır |

## 9 · Değişiklik geçmişi

| tarih | revizyon | değişiklik |
|---|---|---|
| 2026-12-15 | r1 | İlk şartname. Oturum kararıyla SolidCraft ana kaynak, Python betiği yeniden üretim aracı, build123d yalnız STEP alıcısı. Giriş solda, iki derinlik ayrı referanslarda ve bitiş payları simetrik. |
