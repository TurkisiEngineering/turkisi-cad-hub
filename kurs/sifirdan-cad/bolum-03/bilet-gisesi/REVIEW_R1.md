KARAR: APPROVED

# Bağımsız tasarım incelemesi · bilet-gisesi · r1

- Program: SolidCraft CLI 0.59.0, SMLib (program kartı durumu: draft)
- Model: [bilet-gisesi-r1.sc](bilet-gisesi-r1.sc)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · r1
- Tarih: 2026-12-15
- Hazırlayan: design-reviewer · tur 1
- SHA-256: `3b295ce3c5c7896d3bb477b27cd8dd08a22498595a631e8c5f73e65bc8bb86c4`
- Bağımsız ham ölçümler: [rechecked-r1.json](rechecked-r1.json)

**Tasarım kararı** · D1–D199 ve V0–V5 satırlarının tamamı geçti. Açık bulgu yok. Onay, tek gişenin r1 ön tasarım geometrisini kapsar. STEP, teslim görünüşleri ve PDF kendi çıktı incelemelerine tabidir. Müşteri, imalat ve kullanım onayı bu kapsamın dışındadır.

[İstek ve oturum kararını](REQUEST.md), [ders kararlarını](girdi/04-ders/kapsam.md), [konsepti](girdi/02-sartname/01-konsept.pdf), [örnek paftayı](girdi/02-sartname/02-teslim-ornegi.pdf) ve paftanın [beş ayrı görünüşünü](girdi/03-referans/) inceledim. Örnek paftadaki değerleri yazılardan okudum. İlk PDF’deki markalı örnek ve ilan bağlamındaki üretim işleri ölçü kaynağı olarak kullanılmadı.

## R1

Oturum kararı uyarınca düzenlenebilir kaynak SolidCraft. Ayrı kopyada `timeline.compute_all` ile yeniden hesaplanan 53 kutu özelliğinin her biri ayrı bir gövdeyle eşleşti. Katılarda P01–P53 adları tekil, açıklamalı 32 kullanıcı parametresinin tümü hatasız. Birim mm, 1′ = 12″ ve 1″ = 25.4 mm. Konseptteki iki adet için parça başına 1 × 2 ve toplam 53 × 2 = 106 adet. İkinci gişe kaynakta çoğaltılmamış.

[Betik](bilet-gisesi-r1.py) ve [nominal liste](nominals.json) ayrı bir klasöre kopyalandı. Burada `python bilet-gisesi-r1.py --source` ile yeniden üretilen dosyanın SolidCraft `eval` çıktısında 53/53 gövde kaydı, kaynak kopyasından okunanlarla birebir aynı. R4 denemesi düzenlenebilirliği ayrıca sınadı.

## R2

Konseptteki 8′ × 4′ × 8′ gövde 2438.40 × 1219.20 × 2438.40 mm. Ön sol taban köşesi (0, 0, 0). X sağa, Y arkaya, Z yukarı. Perspektifte 4′6″ olan alınlık dış derinliği 1371.60 mm. Ön ve arka taşmalar 76.20 mm. D1–D9, D27 ve V2–V4 ile dış sınırlar X=0.00..2438.40, Y=−76.20..1295.40, Z=0.00..2438.40 mm.

Yan görünüşte 1′3″ + 2′9″ = 4′, yani 381.00 + 838.20 = 1219.20 mm. 3″ burun ön düzlemden başlıyor ve ön kuşağa hizalı. 2¼″ arka paket arka kaplamanın iç yüzünden ölçülüyor. Burundan arka kayda kadar 76.20 + 1219.20 + 57.15 = 1352.55 mm. Arka kuşağın dışına kadar kalan 19.05 mm, 4′6″ zincirini tamamlıyor. Taban derinliği 1276.35 mm.

## R3

Ön görünüşte 6″ + 6′10½″ + 6″ = 94½″. 8′ genişlikte kalan 1½″ iki uçta ¾″ olarak ölçüldü. D13–D21 ve D40 ile 19.05 + 152.40 + 2095.50 + 152.40 + 19.05 = 2438.40 mm. P19 ve P20 dönüşlerinin karşı yüzleri arası doğrudan 2095.50 mm. Banko üstü, net pencere ve alınlık 3′4″ + 3′4″ + 1′4″ = 1016.00 + 1016.00 + 406.40 mm. P15 üstünden P39 altına yüz mesafesi de 1016.00 mm. Pencere boyunca hizmeti kesen parça yok (D38).

## R4

Ders kararındaki sol giriş P05 ile P09 arasındadır. Karşı yüzler arası doğrudan ölçüm 838.20 mm. P01 üstünden P46 altına yükseklik 2014.00 mm. P06 sağ yanı, P09 ve P10 arkayı kapatıyor. `parameters.change` ve `timeline.compute_all` ile aynı çalışma kopyasını iki kez yeniden hesapladım.

| entry_right | P05 X (mm) | P06 X (mm) | Giriş neti (mm) | Girişte / pencerede engel | Çakışan çift |
|---|---|---|---|---|---|
| 0 · kaynak | 0.00..18.00 | 2420.40..2438.40 | 838.20 × 2014.00 | 0 / 0 | 0 |
| 1 · sağ | 2420.40..2438.40 | 0.00..18.00 | 838.20 × 2014.00 | 0 / 0 | 0 |
| 0 · dönüş | 0.00..18.00 | 2420.40..2438.40 | 838.20 × 2014.00 | 0 / 0 | 0 |

Yalnız P05 ve P06 yön değişiminde yer değiştirdi. Dönüşte 53 parçanın tüm eksen uçları ilk ölçümlerle aynı. Her üç durumda 171 yüz teması tek bağlı grup verdi. Kaynak özeti korunuyor.

## R5

Giriş görünüşündeki sürekli raf, ortadaki iki destek arasında. D22–D26 ile taban kalınlığı 18.00 mm, raf derinliği 363.00 mm, raf üstü 818.00 mm, P12–P14 net yüz mesafesi 180.00 mm ve banko toplam derinliği 457.20 mm. D41–D100 içinde taban ve düz panel kalınlıkları 18.00 mm, kenar bitişlerinin cephe genişlikleri 19.05 mm.

Ortak iki pozitif eksen boyunun çarpımıyla P11–P12, P12–P13 ve P13–P14 temaslarının her biri 6534.0 mm². P14, P15’ten iki yanda 1.05 mm geniş (D28–D29). P03 ve P04 ile P14 arasında doğrudan yüz mesafeleri 0.00 mm, temasların her biri 1.05 × 18.00 = 18.9 mm². Bu küçük alanlar yalnız geometrik oturmayı gösterir.

## R6

Arka ve perspektif örnekleriyle karşılaştırdım. P21–P25 arasındaki dört gözün her birinde 564.60 mm net genişlik var. P26–P37, Z=63.00, 762.00 ve 1524.00 mm eksenlerinde dörder kayıt. Her yatay kayıt iki dikmeye, arka takviyelerin tümü en az bir arka panele temas ediyor. P23 orta dikmesinin P09 ve P10 ile temasları ayrı ayrı 36252.0 mm².

Alt ve üst kuşakların her birinde dört parça ve dört köşe teması var. P52 ve P53, P40 ile P41 arasında uzanıyor. D30–D34 ve D101–D199 ile bu parçaların sayıları, uçları ve boyları T5–T6 ile uyumlu.

## R7

Ayrı SolidCraft işleminde `--validation each_feature` ile her özelliği yeniden hesapladım. Zaman çizelgesinde bastırılmış veya geri alınmış özellik, hata ya da uyarı yok. `inspect.measure` ile 53 kapalı ve pozitif hacimli gövdenin her birinde 1 kabuk, 6 yüz, 12 kenar, 8 köşe ölçüldü. `model.faces` ile 318 düz yüzün normalleri, alanları ve alan merkezlerinin eksen düzlemleri kontrol edildi. 159 boy, her parça için üç uç farkıyla karşılaştırıldı. 53 hacim hem parça nominali hem ölçülen üç boyun çarpımıyla uyumlu.

1378 parça çiftinde ortak eksen boylarını hesapladım. İki pozitif boy ve üçüncü eksende çakışık düzlem veren 171 yüz temasının tümü tek grup oluşturuyor. Ayrıca `inspect.interference` içinde `skip_within=null` ile çekirdek 188 aday çifti kesiştirdi. Atlanan veya açık çift yok, ortak hacimli çift sayısı sıfır. P01–P02, P07–P08, P09–P10 ve P38–P39 orta eklerinin temas alanları sırasıyla 22974.3, 17640.0, 36252.0 ve 23392.8 mm².

D37–D38 için her gövdeyi şartname §5’teki tam giriş ve servis hacimleriyle üç eksende sınadım. Her ikisinde de içeri taşan katı sayısı sıfır. Hesapta 64 makine adımı (en büyük koordinatta 2.91 × 10⁻¹¹ mm) düzeyindeki sayısal artıkları karşılıklı düzlemler ve çekirdek sorgusuyla ayırdım. P03–P07’de X sınır kutularının 8.53 × 10⁻¹⁴ mm örtüşmesi, P07 yüz normalinin Y bileşeninin mutlak değeri 4.74 × 10⁻¹⁵ ile 18.00 mm panel boyunun çarpımına karşılık geliyor. Yeniden seçilen yüzler 180.00° ve 0.00 mm mesafe verdi. Tek başına bu çifte uygulanan çekirdek kesişimi de sıfır. Ders toleransları değiştirilmedi.

## R8

P06 dış yüzü X=2438.40 mm düzleminde Y=18.00..1219.20 ve Z=18.00..2032.00 mm. Y=266.70..952.50 ve Z=1016.00..2032.00 mm alanı yüz içinde kalır. Ölçü farkları 685.80 × 1016.00 mm, yani 27″ × 40″. Sol açıklık perde notu için mevcut. Modelde işaret, perde ve afiş katısı bulunmuyor. Teslim görünüşlerinin yönleri, markasız pafta ve notlar çıktı aşamasında denetlenecek.

## R9

STEP ve çizim için referans, 53 ayrı katı ve V1’de 463484472.1200001 mm³ toplam hacimdir. Uçlar V2–V4, ana ölçüler D1–D40, parça aralıkları D41–D199 içinde. Tek gişenin STEP geri okuması, AP şeması, A2 yatay pafta, birinci açı simgesi, 1:20 ölçek, antet ve ölçülerin geri okunması çıktı denetimine bırakıldı.

## R10

Ders kapsamına göre bölünmüş taban, ön ve arka paneller ile tavanın ortak ek düzlemi X=1219.20 mm. Bu ayrım taşıma ve tekrar kurma için başlangıç sağlar. Tam genişlikteki 2438.40 mm çevre kayıtları için saha geçişi ve tedarik boyları ayrıca doğrulanmalı. Q1–Q4 kapsamında gerçek malzeme ve toleranslar, bağlantılar, yükler, sabitleme, perde ve afiş uygulaması açık. İlan teslimat örneğidir. Üretim paketi ve montaj talimatı bu incelemeye dahil edilmedi. Nihai dosya yolları ile iş akışı sonucu teslimde doğrulanacak.

## Karşı test

Bir gişenin toplam hacmi ve dış sınırları, kapalı panelin yanlış tarafta olması halinde de aynı kalabilir. Bu nedenle `inspect.measure` komutunun `within` sorgusunu giriş ve servis taraflarında dışarıdan başlayacak biçimde ayrıca denedim. Sınır temasını ayırmak için boşluğun iç kenarlarından 0.01 mm çekilen sorgu, ardından 0.50 mm taşırılan bir kontrol hacmi kullandım. D37–D38’in tam boyutlu testleri ayrıca korundu.

- Sol girişte X=−100.00..2420.39, sağ girişte X=18.01..2538.40 mm. İki yönde de Y=381.01..1219.19, Z=18.01..2031.99 mm geçiş boş. Y alt sınırını 380.50 mm’ye taşıyınca P05, P11, P12, P13 ve P14 bulundu. Aynı geçişi iki dış yana uzatınca yalnız P06 bulundu.
- Servis kontrolü X=171.46..2266.94, Y=−176.20..1219.19, Z=1016.01..2031.99 mm içinde boş. X=170.95..2267.45 mm aralığına büyütünce P17–P20’nin dördü de bulundu. Dönüş panelleri dikmelerle aynı net açıklığı koruyor.
- Aynı sorgularda sol, sağ ve geri alınmış sol durumlarında parça kümeleri özdeş. Sınırı aşan denemelerde beklenen parçaların görülmesi yanlış yönden veya uzakta kalan bir boş sorgu ihtimalini eledi.

## İnceleme görünüşleri

SolidCraft `snapshot` ile üretilen dört PNG’yi açtım. Kadrajlar tam, kesilen yüzler taralı. Her görsel 1450 × 1450 piksel. Boyut kanıtı CAD ölçümleridir.

| Dosya | Bakış | İncelenen bölge |
|---|---|---|
| [İzometrik](views/bilet-gisesi-r1-izo.png) | +X, −Y, +Z köşesinden | Kapalı sağ yan, servis açıklığı, üst kayıtlar ve çevre kuşakları |
| [X=1218](views/bilet-gisesi-r1-kesit-x1218.png) | −X | P11 ve P13 orta destekleri, raf, burun, açık geçiş, arka orta dikme |
| [Y=70](views/bilet-gisesi-r1-kesit-y70.png) | +Y | Dikme dönüşleri, iki raf gözü, orta destekler ve üst kayıtlar |
| [Z=1524](views/bilet-gisesi-r1-kesit-z1524.png) | −Z | Sol giriş, kapalı sağ yan, pencere neti ve arka takviyeler |

## Ölçüm farkı

Bağımsız ölçüm kaydından sonra [doğrulama raporunu](VERIFY_R1.md), [ilk ölçümleri](measured-r1.json) ve [model günlüğünü](MODEL_LOG.md) karşılaştırdım. İki ham ölçüm dosyasındaki 205 kimliğin tüm sayıları ve aralık uçları birebir eşleşti. Önceki tur bulgusu yok.

V1’de `math.fsum` toplamı ile çekirdeğin ardışık toplamı 463484472.1200004 mm³ arasındaki 2.98 × 10⁻⁷ mm³ fark, toplama sırasından kaynaklanıyor. Ek parça kontrolünde P16 X boyunun ikili kayan nokta hesabı 2400.2999999999997 mm. 2400.3 nominalinden fark, ondalık yazımdan çıkarıldığında −3.0 × 10⁻¹³ mm ve ikili doğrudan çıkarıldığında −4.55 × 10⁻¹³ mm. Her iki hesap aynı uç değerlerini kullanır. Kabulde ±0.10 mm ve ±0.5% ders ölçütleri, adetlerde tam eşitlik geçerlidir.

## Bağımsız ölçüm tablosu

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Gövde genişliği | 2438.4 | ±0.10 | 2438.40 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P02.xmax − P01.xmin |
| D2 | Gövde derinliği | 1219.2 | ±0.10 | 1219.20 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P06.ymax − P03.ymin |
| D3 | Toplam yükseklik | 2438.4 | ±0.10 | 2438.40 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P48.zmax − P01.zmin |
| D4 | Alınlık dış derinliği | 1371.6 | ±0.10 | 1371.60 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P45.ymax − P44.ymin |
| D5 | Alınlık ön taşma | 76.2 | ±0.10 | 76.20 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P03.ymin − P44.ymin |
| D6 | Alınlık arka taşma | 76.2 | ±0.10 | 76.20 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P45.ymax − P06.ymax |
| D7 | Banko ön çıkma | 76.2 | ±0.10 | 76.20 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P03.ymin − P15.ymin |
| D8 | Arka kaplama ve kayıt | 57.15 | ±0.10 | 57.15 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P21.ymax − P09.ymin |
| D9 | Taban derinliği | 1276.35 | ±0.10 | 1276.35 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P01.ymax − P01.ymin |
| D10 | Giriş ön dolu kesim | 381 | ±0.10 | 381.00 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P05.ymax − P03.ymin |
| D11 | Giriş net genişliği | 838.2 | ±0.10 | 838.20 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P09.ymin − P05.ymax |
| D12 | Giriş net yüksekliği | 2014 | ±0.10 | 2014.00 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P46.zmin − P01.zmax |
| D13 | Pencere net genişliği | 2095.5 | ±0.10 | 2095.50 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P18.xmin − P17.xmax |
| D14 | Pencere net yüksekliği | 1016 | ±0.10 | 1016.00 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P38.zmin − P15.zmax |
| D15 | Banko üst kotu | 1016 | ±0.10 | 1016.00 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P15.zmax |
| D16 | Alınlık alt kotu | 2032 | ±0.10 | 2032.00 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P38.zmin |
| D17 | Alınlık yüksekliği | 406.4 | ±0.10 | 406.40 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P40.zmax − P40.zmin |
| D18 | Ön sol bitiş | 19.05 | ±0.10 | 19.05 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P03.xmax − P03.xmin |
| D19 | Ön sağ bitiş | 19.05 | ±0.10 | 19.05 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P04.xmax − P04.xmin |
| D20 | Ön sol dikme | 152.4 | ±0.10 | 152.40 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P17.xmax − P17.xmin |
| D21 | Ön sağ dikme | 152.4 | ±0.10 | 152.40 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P18.xmax − P18.xmin |
| D22 | Taban kalınlığı | 18 | ±0.10 | 18.00 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P01.zmax − P01.zmin |
| D23 | Raf derinliği | 363 | ±0.10 | 363.00 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P12.ymax − P12.ymin |
| D24 | Raf üst kotu | 818 | ±0.10 | 818.00 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P12.zmax |
| D25 | Raf net yüksekliği | 180 | ±0.10 | 180.00 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P14.zmin − P12.zmax |
| D26 | Banko toplam derinliği | 457.2 | ±0.10 | 457.20 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P14.ymax − P15.ymin |
| D27 | Arka kayıttan alınlık dışına pay | 19.05 | ±0.10 | 19.05 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P45.ymax − P21.ymax |
| D28 | İç tabla sol genişleme | 1.05 | ±0.10 | 1.05 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P15.xmin − P14.xmin |
| D29 | İç tabla sağ genişleme | 1.05 | ±0.10 | 1.05 | 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, P14.xmax − P15.xmax |
| D30 | Arka dikme sayısı | 5 | 0 | 5 | 0 | adet | GEÇTİ | SolidCraft inspect.measure, arka kaplama arkasında tam boy katılar |
| D31 | Arka göz sayısı | 4 | 0 | 4 | 0 | adet | GEÇTİ | SolidCraft inspect.measure, ardışık arka dikmeler arasında pozitif X aralıkları |
| D32 | Yatay arka kayıt sayısı | 12 | 0 | 12 | 0 | adet | GEÇTİ | SolidCraft inspect.measure, arka pakette iki dikmeye değen yatay parçalar |
| D33 | Çevre kuşağı parça sayısı | 8 | 0 | 8 | 0 | adet | GEÇTİ | SolidCraft inspect.measure, alınlıkta dış X sınırlarına değen çevre kayıtları |
| D34 | Enine üst kayıt sayısı | 2 | 0 | 2 | 0 | adet | GEÇTİ | SolidCraft inspect.measure, üstte tavan iç açıklığı üstünde Y yönlü kayıtlar |
| D35 | Geçerli katı sayısı | 53 | 0 | 53 | 0 | adet | GEÇTİ | SolidCraft each_feature, SMLib tek kabuk, altı düz yüz, pozitif hacim, kapalı gövde ve zaman çizelgesi |
| D36 | Pozitif hacimde kesişen çiftler | 0 | 0 | 0 | 0 | adet | GEÇTİ | SolidCraft inspect.measure ve model.faces, 1378 çift için üç eksenli örtüşme ve inspect.interference |
| D37 | Girişe giren parça sayısı | 0 | 0 | 0 | 0 | adet | GEÇTİ | SolidCraft inspect.measure ve model.faces, giriş boşluğuna göre 53 katıda üç eksenli örtüşme |
| D38 | Pencereye giren parça sayısı | 0 | 0 | 0 | 0 | adet | GEÇTİ | SolidCraft inspect.measure ve model.faces, servis boşluğuna göre 53 katıda üç eksenli örtüşme |
| D39 | Yüz temasıyla bağlı parça grubu | 1 | 0 | 1 | 0 | adet | GEÇTİ | SolidCraft model.faces ve inspect.measure, pozitif alanlı temaslar üzerinden bağlı bileşenler |
| D40 | Ön dikme sayısı | 2 | 0 | 2 | 0 | adet | GEÇTİ | SolidCraft inspect.measure, ön düzlemde banko ile tavan arasında tam boy dikmeler |
| D41 | P01 · Taban sol · X | 0..1219.2 | ±0.10 | 0.00..1219.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P01 X min ve maks, model.faces ile teyit |
| D42 | P01 · Taban sol · Y | 0..1276.35 | ±0.10 | 0.00..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P01 Y min ve maks, model.faces ile teyit |
| D43 | P01 · Taban sol · Z | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P01 Z min ve maks, model.faces ile teyit |
| D44 | P02 · Taban sağ · X | 1219.2..2438.4 | ±0.10 | 1219.20..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P02 X min ve maks, model.faces ile teyit |
| D45 | P02 · Taban sağ · Y | 0..1276.35 | ±0.10 | 0.00..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P02 Y min ve maks, model.faces ile teyit |
| D46 | P02 · Taban sağ · Z | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P02 Z min ve maks, model.faces ile teyit |
| D47 | P03 · Ön bitiş sol · X | 0..19.05 | ±0.10 | 0.00..19.05 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P03 X min ve maks, model.faces ile teyit |
| D48 | P03 · Ön bitiş sol · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P03 Y min ve maks, model.faces ile teyit |
| D49 | P03 · Ön bitiş sol · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P03 Z min ve maks, model.faces ile teyit |
| D50 | P04 · Ön bitiş sağ · X | 2419.35..2438.4 | ±0.10 | 2419.35..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P04 X min ve maks, model.faces ile teyit |
| D51 | P04 · Ön bitiş sağ · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P04 Y min ve maks, model.faces ile teyit |
| D52 | P04 · Ön bitiş sağ · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P04 Z min ve maks, model.faces ile teyit |
| D53 | P05 · Giriş yanı · X | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P05 X min ve maks, model.faces ile teyit |
| D54 | P05 · Giriş yanı · Y | 18..381 | ±0.10 | 18.00..381.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P05 Y min ve maks, model.faces ile teyit |
| D55 | P05 · Giriş yanı · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P05 Z min ve maks, model.faces ile teyit |
| D56 | P06 · Kapalı yan · X | 2420.4..2438.4 | ±0.10 | 2420.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P06 X min ve maks, model.faces ile teyit |
| D57 | P06 · Kapalı yan · Y | 18..1219.2 | ±0.10 | 18.00..1219.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P06 Y min ve maks, model.faces ile teyit |
| D58 | P06 · Kapalı yan · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P06 Z min ve maks, model.faces ile teyit |
| D59 | P07 · Ön panel sol · X | 19.05..1219.2 | ±0.10 | 19.05..1219.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P07 X min ve maks, model.faces ile teyit |
| D60 | P07 · Ön panel sol · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P07 Y min ve maks, model.faces ile teyit |
| D61 | P07 · Ön panel sol · Z | 18..998 | ±0.10 | 18.00..998.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P07 Z min ve maks, model.faces ile teyit |
| D62 | P08 · Ön panel sağ · X | 1219.2..2419.35 | ±0.10 | 1219.20..2419.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P08 X min ve maks, model.faces ile teyit |
| D63 | P08 · Ön panel sağ · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P08 Y min ve maks, model.faces ile teyit |
| D64 | P08 · Ön panel sağ · Z | 18..998 | ±0.10 | 18.00..998.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P08 Z min ve maks, model.faces ile teyit |
| D65 | P09 · Arka panel sol · X | 0..1219.2 | ±0.10 | 0.00..1219.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P09 X min ve maks, model.faces ile teyit |
| D66 | P09 · Arka panel sol · Y | 1219.2..1237.2 | ±0.10 | 1219.20..1237.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P09 Y min ve maks, model.faces ile teyit |
| D67 | P09 · Arka panel sol · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P09 Z min ve maks, model.faces ile teyit |
| D68 | P10 · Arka panel sağ · X | 1219.2..2438.4 | ±0.10 | 1219.20..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P10 X min ve maks, model.faces ile teyit |
| D69 | P10 · Arka panel sağ · Y | 1219.2..1237.2 | ±0.10 | 1219.20..1237.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P10 Y min ve maks, model.faces ile teyit |
| D70 | P10 · Arka panel sağ · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P10 Z min ve maks, model.faces ile teyit |
| D71 | P11 · Raf altı orta destek · X | 1210.2..1228.2 | ±0.10 | 1210.20..1228.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P11 X min ve maks, model.faces ile teyit |
| D72 | P11 · Raf altı orta destek · Y | 18..381 | ±0.10 | 18.00..381.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P11 Y min ve maks, model.faces ile teyit |
| D73 | P11 · Raf altı orta destek · Z | 18..800 | ±0.10 | 18.00..800.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P11 Z min ve maks, model.faces ile teyit |
| D74 | P12 · Alt raf · X | 18..2420.4 | ±0.10 | 18.00..2420.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P12 X min ve maks, model.faces ile teyit |
| D75 | P12 · Alt raf · Y | 18..381 | ±0.10 | 18.00..381.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P12 Y min ve maks, model.faces ile teyit |
| D76 | P12 · Alt raf · Z | 800..818 | ±0.10 | 800.00..818.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P12 Z min ve maks, model.faces ile teyit |
| D77 | P13 · Raf üstü orta destek · X | 1210.2..1228.2 | ±0.10 | 1210.20..1228.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P13 X min ve maks, model.faces ile teyit |
| D78 | P13 · Raf üstü orta destek · Y | 18..381 | ±0.10 | 18.00..381.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P13 Y min ve maks, model.faces ile teyit |
| D79 | P13 · Raf üstü orta destek · Z | 818..998 | ±0.10 | 818.00..998.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P13 Z min ve maks, model.faces ile teyit |
| D80 | P14 · Banko iç tabla · X | 18..2420.4 | ±0.10 | 18.00..2420.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P14 X min ve maks, model.faces ile teyit |
| D81 | P14 · Banko iç tabla · Y | 18..381 | ±0.10 | 18.00..381.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P14 Y min ve maks, model.faces ile teyit |
| D82 | P14 · Banko iç tabla · Z | 998..1016 | ±0.10 | 998.00..1016.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P14 Z min ve maks, model.faces ile teyit |
| D83 | P15 · Banko ön tabla · X | 19.05..2419.35 | ±0.10 | 19.05..2419.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P15 X min ve maks, model.faces ile teyit |
| D84 | P15 · Banko ön tabla · Y | -76.2..18 | ±0.10 | -76.20..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P15 Y min ve maks, model.faces ile teyit |
| D85 | P15 · Banko ön tabla · Z | 998..1016 | ±0.10 | 998.00..1016.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P15 Z min ve maks, model.faces ile teyit |
| D86 | P16 · Banko ön kayıt · X | 19.05..2419.35 | ±0.10 | 19.05..2419.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P16 X min ve maks, model.faces ile teyit |
| D87 | P16 · Banko ön kayıt · Y | -76.2..-58.2 | ±0.10 | -76.20..-58.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P16 Y min ve maks, model.faces ile teyit |
| D88 | P16 · Banko ön kayıt · Z | 962..998 | ±0.10 | 962.00..998.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P16 Z min ve maks, model.faces ile teyit |
| D89 | P17 · Ön dikme sol · X | 19.05..171.45 | ±0.10 | 19.05..171.45 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P17 X min ve maks, model.faces ile teyit |
| D90 | P17 · Ön dikme sol · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P17 Y min ve maks, model.faces ile teyit |
| D91 | P17 · Ön dikme sol · Z | 1016..2032 | ±0.10 | 1016.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P17 Z min ve maks, model.faces ile teyit |
| D92 | P18 · Ön dikme sağ · X | 2266.95..2419.35 | ±0.10 | 2266.95..2419.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P18 X min ve maks, model.faces ile teyit |
| D93 | P18 · Ön dikme sağ · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P18 Y min ve maks, model.faces ile teyit |
| D94 | P18 · Ön dikme sağ · Z | 1016..2032 | ±0.10 | 1016.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P18 Z min ve maks, model.faces ile teyit |
| D95 | P19 · Dikme dönüşü sol · X | 153.45..171.45 | ±0.10 | 153.45..171.45 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P19 X min ve maks, model.faces ile teyit |
| D96 | P19 · Dikme dönüşü sol · Y | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P19 Y min ve maks, model.faces ile teyit |
| D97 | P19 · Dikme dönüşü sol · Z | 1016..2032 | ±0.10 | 1016.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P19 Z min ve maks, model.faces ile teyit |
| D98 | P20 · Dikme dönüşü sağ · X | 2266.95..2284.95 | ±0.10 | 2266.95..2284.95 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P20 X min ve maks, model.faces ile teyit |
| D99 | P20 · Dikme dönüşü sağ · Y | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P20 Y min ve maks, model.faces ile teyit |
| D100 | P20 · Dikme dönüşü sağ · Z | 1016..2032 | ±0.10 | 1016.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P20 Z min ve maks, model.faces ile teyit |
| D101 | P21 · Arka dikme 1 · X | 0..36 | ±0.10 | 0.00..36.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P21 X min ve maks, model.faces ile teyit |
| D102 | P21 · Arka dikme 1 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P21 Y min ve maks, model.faces ile teyit |
| D103 | P21 · Arka dikme 1 · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P21 Z min ve maks, model.faces ile teyit |
| D104 | P22 · Arka dikme 2 · X | 600.6..636.6 | ±0.10 | 600.60..636.60 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P22 X min ve maks, model.faces ile teyit |
| D105 | P22 · Arka dikme 2 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P22 Y min ve maks, model.faces ile teyit |
| D106 | P22 · Arka dikme 2 · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P22 Z min ve maks, model.faces ile teyit |
| D107 | P23 · Arka dikme 3 · X | 1201.2..1237.2 | ±0.10 | 1201.20..1237.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P23 X min ve maks, model.faces ile teyit |
| D108 | P23 · Arka dikme 3 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P23 Y min ve maks, model.faces ile teyit |
| D109 | P23 · Arka dikme 3 · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P23 Z min ve maks, model.faces ile teyit |
| D110 | P24 · Arka dikme 4 · X | 1801.8..1837.8 | ±0.10 | 1801.80..1837.80 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P24 X min ve maks, model.faces ile teyit |
| D111 | P24 · Arka dikme 4 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P24 Y min ve maks, model.faces ile teyit |
| D112 | P24 · Arka dikme 4 · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P24 Z min ve maks, model.faces ile teyit |
| D113 | P25 · Arka dikme 5 · X | 2402.4..2438.4 | ±0.10 | 2402.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P25 X min ve maks, model.faces ile teyit |
| D114 | P25 · Arka dikme 5 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P25 Y min ve maks, model.faces ile teyit |
| D115 | P25 · Arka dikme 5 · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P25 Z min ve maks, model.faces ile teyit |
| D116 | P26 · Arka alt kayıt 1 · X | 36..600.6 | ±0.10 | 36.00..600.60 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P26 X min ve maks, model.faces ile teyit |
| D117 | P26 · Arka alt kayıt 1 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P26 Y min ve maks, model.faces ile teyit |
| D118 | P26 · Arka alt kayıt 1 · Z | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P26 Z min ve maks, model.faces ile teyit |
| D119 | P27 · Arka alt kayıt 2 · X | 636.6..1201.2 | ±0.10 | 636.60..1201.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P27 X min ve maks, model.faces ile teyit |
| D120 | P27 · Arka alt kayıt 2 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P27 Y min ve maks, model.faces ile teyit |
| D121 | P27 · Arka alt kayıt 2 · Z | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P27 Z min ve maks, model.faces ile teyit |
| D122 | P28 · Arka alt kayıt 3 · X | 1237.2..1801.8 | ±0.10 | 1237.20..1801.80 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P28 X min ve maks, model.faces ile teyit |
| D123 | P28 · Arka alt kayıt 3 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P28 Y min ve maks, model.faces ile teyit |
| D124 | P28 · Arka alt kayıt 3 · Z | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P28 Z min ve maks, model.faces ile teyit |
| D125 | P29 · Arka alt kayıt 4 · X | 1837.8..2402.4 | ±0.10 | 1837.80..2402.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P29 X min ve maks, model.faces ile teyit |
| D126 | P29 · Arka alt kayıt 4 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P29 Y min ve maks, model.faces ile teyit |
| D127 | P29 · Arka alt kayıt 4 · Z | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P29 Z min ve maks, model.faces ile teyit |
| D128 | P30 · Arka orta kayıt 1 · X | 36..600.6 | ±0.10 | 36.00..600.60 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P30 X min ve maks, model.faces ile teyit |
| D129 | P30 · Arka orta kayıt 1 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P30 Y min ve maks, model.faces ile teyit |
| D130 | P30 · Arka orta kayıt 1 · Z | 717..807 | ±0.10 | 717.00..807.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P30 Z min ve maks, model.faces ile teyit |
| D131 | P31 · Arka orta kayıt 2 · X | 636.6..1201.2 | ±0.10 | 636.60..1201.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P31 X min ve maks, model.faces ile teyit |
| D132 | P31 · Arka orta kayıt 2 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P31 Y min ve maks, model.faces ile teyit |
| D133 | P31 · Arka orta kayıt 2 · Z | 717..807 | ±0.10 | 717.00..807.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P31 Z min ve maks, model.faces ile teyit |
| D134 | P32 · Arka orta kayıt 3 · X | 1237.2..1801.8 | ±0.10 | 1237.20..1801.80 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P32 X min ve maks, model.faces ile teyit |
| D135 | P32 · Arka orta kayıt 3 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P32 Y min ve maks, model.faces ile teyit |
| D136 | P32 · Arka orta kayıt 3 · Z | 717..807 | ±0.10 | 717.00..807.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P32 Z min ve maks, model.faces ile teyit |
| D137 | P33 · Arka orta kayıt 4 · X | 1837.8..2402.4 | ±0.10 | 1837.80..2402.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P33 X min ve maks, model.faces ile teyit |
| D138 | P33 · Arka orta kayıt 4 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P33 Y min ve maks, model.faces ile teyit |
| D139 | P33 · Arka orta kayıt 4 · Z | 717..807 | ±0.10 | 717.00..807.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P33 Z min ve maks, model.faces ile teyit |
| D140 | P34 · Arka üst kayıt 1 · X | 36..600.6 | ±0.10 | 36.00..600.60 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P34 X min ve maks, model.faces ile teyit |
| D141 | P34 · Arka üst kayıt 1 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P34 Y min ve maks, model.faces ile teyit |
| D142 | P34 · Arka üst kayıt 1 · Z | 1479..1569 | ±0.10 | 1479.00..1569.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P34 Z min ve maks, model.faces ile teyit |
| D143 | P35 · Arka üst kayıt 2 · X | 636.6..1201.2 | ±0.10 | 636.60..1201.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P35 X min ve maks, model.faces ile teyit |
| D144 | P35 · Arka üst kayıt 2 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P35 Y min ve maks, model.faces ile teyit |
| D145 | P35 · Arka üst kayıt 2 · Z | 1479..1569 | ±0.10 | 1479.00..1569.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P35 Z min ve maks, model.faces ile teyit |
| D146 | P36 · Arka üst kayıt 3 · X | 1237.2..1801.8 | ±0.10 | 1237.20..1801.80 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P36 X min ve maks, model.faces ile teyit |
| D147 | P36 · Arka üst kayıt 3 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P36 Y min ve maks, model.faces ile teyit |
| D148 | P36 · Arka üst kayıt 3 · Z | 1479..1569 | ±0.10 | 1479.00..1569.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P36 Z min ve maks, model.faces ile teyit |
| D149 | P37 · Arka üst kayıt 4 · X | 1837.8..2402.4 | ±0.10 | 1837.80..2402.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P37 X min ve maks, model.faces ile teyit |
| D150 | P37 · Arka üst kayıt 4 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P37 Y min ve maks, model.faces ile teyit |
| D151 | P37 · Arka üst kayıt 4 · Z | 1479..1569 | ±0.10 | 1479.00..1569.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P37 Z min ve maks, model.faces ile teyit |
| D152 | P38 · Tavan sol · X | 36..1219.2 | ±0.10 | 36.00..1219.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P38 X min ve maks, model.faces ile teyit |
| D153 | P38 · Tavan sol · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P38 Y min ve maks, model.faces ile teyit |
| D154 | P38 · Tavan sol · Z | 2032..2050 | ±0.10 | 2032.00..2050.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P38 Z min ve maks, model.faces ile teyit |
| D155 | P39 · Tavan sağ · X | 1219.2..2402.4 | ±0.10 | 1219.20..2402.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P39 X min ve maks, model.faces ile teyit |
| D156 | P39 · Tavan sağ · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P39 Y min ve maks, model.faces ile teyit |
| D157 | P39 · Tavan sağ · Z | 2032..2050 | ±0.10 | 2032.00..2050.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P39 Z min ve maks, model.faces ile teyit |
| D158 | P40 · Alınlık ön · X | 18..2420.4 | ±0.10 | 18.00..2420.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P40 X min ve maks, model.faces ile teyit |
| D159 | P40 · Alınlık ön · Y | -58.2..-40.2 | ±0.10 | -58.20..-40.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P40 Y min ve maks, model.faces ile teyit |
| D160 | P40 · Alınlık ön · Z | 2032..2438.4 | ±0.10 | 2032.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P40 Z min ve maks, model.faces ile teyit |
| D161 | P41 · Alınlık arka · X | 18..2420.4 | ±0.10 | 18.00..2420.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P41 X min ve maks, model.faces ile teyit |
| D162 | P41 · Alınlık arka · Y | 1259.4..1277.4 | ±0.10 | 1259.40..1277.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P41 Y min ve maks, model.faces ile teyit |
| D163 | P41 · Alınlık arka · Z | 2032..2438.4 | ±0.10 | 2032.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P41 Z min ve maks, model.faces ile teyit |
| D164 | P42 · Alınlık sol · X | 18..36 | ±0.10 | 18.00..36.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P42 X min ve maks, model.faces ile teyit |
| D165 | P42 · Alınlık sol · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P42 Y min ve maks, model.faces ile teyit |
| D166 | P42 · Alınlık sol · Z | 2032..2438.4 | ±0.10 | 2032.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P42 Z min ve maks, model.faces ile teyit |
| D167 | P43 · Alınlık sağ · X | 2402.4..2420.4 | ±0.10 | 2402.40..2420.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P43 X min ve maks, model.faces ile teyit |
| D168 | P43 · Alınlık sağ · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P43 Y min ve maks, model.faces ile teyit |
| D169 | P43 · Alınlık sağ · Z | 2032..2438.4 | ±0.10 | 2032.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P43 Z min ve maks, model.faces ile teyit |
| D170 | P44 · Alt kuşak ön · X | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P44 X min ve maks, model.faces ile teyit |
| D171 | P44 · Alt kuşak ön · Y | -76.2..-58.2 | ±0.10 | -76.20..-58.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P44 Y min ve maks, model.faces ile teyit |
| D172 | P44 · Alt kuşak ön · Z | 2032..2086 | ±0.10 | 2032.00..2086.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P44 Z min ve maks, model.faces ile teyit |
| D173 | P45 · Alt kuşak arka · X | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P45 X min ve maks, model.faces ile teyit |
| D174 | P45 · Alt kuşak arka · Y | 1277.4..1295.4 | ±0.10 | 1277.40..1295.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P45 Y min ve maks, model.faces ile teyit |
| D175 | P45 · Alt kuşak arka · Z | 2032..2086 | ±0.10 | 2032.00..2086.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P45 Z min ve maks, model.faces ile teyit |
| D176 | P46 · Alt kuşak sol · X | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P46 X min ve maks, model.faces ile teyit |
| D177 | P46 · Alt kuşak sol · Y | -58.2..1277.4 | ±0.10 | -58.20..1277.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P46 Y min ve maks, model.faces ile teyit |
| D178 | P46 · Alt kuşak sol · Z | 2032..2086 | ±0.10 | 2032.00..2086.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P46 Z min ve maks, model.faces ile teyit |
| D179 | P47 · Alt kuşak sağ · X | 2420.4..2438.4 | ±0.10 | 2420.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P47 X min ve maks, model.faces ile teyit |
| D180 | P47 · Alt kuşak sağ · Y | -58.2..1277.4 | ±0.10 | -58.20..1277.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P47 Y min ve maks, model.faces ile teyit |
| D181 | P47 · Alt kuşak sağ · Z | 2032..2086 | ±0.10 | 2032.00..2086.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P47 Z min ve maks, model.faces ile teyit |
| D182 | P48 · Üst kuşak ön · X | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P48 X min ve maks, model.faces ile teyit |
| D183 | P48 · Üst kuşak ön · Y | -76.2..-58.2 | ±0.10 | -76.20..-58.20 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P48 Y min ve maks, model.faces ile teyit |
| D184 | P48 · Üst kuşak ön · Z | 2384.4..2438.4 | ±0.10 | 2384.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P48 Z min ve maks, model.faces ile teyit |
| D185 | P49 · Üst kuşak arka · X | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P49 X min ve maks, model.faces ile teyit |
| D186 | P49 · Üst kuşak arka · Y | 1277.4..1295.4 | ±0.10 | 1277.40..1295.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P49 Y min ve maks, model.faces ile teyit |
| D187 | P49 · Üst kuşak arka · Z | 2384.4..2438.4 | ±0.10 | 2384.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P49 Z min ve maks, model.faces ile teyit |
| D188 | P50 · Üst kuşak sol · X | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P50 X min ve maks, model.faces ile teyit |
| D189 | P50 · Üst kuşak sol · Y | -58.2..1277.4 | ±0.10 | -58.20..1277.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P50 Y min ve maks, model.faces ile teyit |
| D190 | P50 · Üst kuşak sol · Z | 2384.4..2438.4 | ±0.10 | 2384.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P50 Z min ve maks, model.faces ile teyit |
| D191 | P51 · Üst kuşak sağ · X | 2420.4..2438.4 | ±0.10 | 2420.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P51 X min ve maks, model.faces ile teyit |
| D192 | P51 · Üst kuşak sağ · Y | -58.2..1277.4 | ±0.10 | -58.20..1277.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P51 Y min ve maks, model.faces ile teyit |
| D193 | P51 · Üst kuşak sağ · Z | 2384.4..2438.4 | ±0.10 | 2384.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P51 Z min ve maks, model.faces ile teyit |
| D194 | P52 · Üst enine kayıt 1 · X | 803.8..821.8 | ±0.10 | 803.80..821.80 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P52 X min ve maks, model.faces ile teyit |
| D195 | P52 · Üst enine kayıt 1 · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P52 Y min ve maks, model.faces ile teyit |
| D196 | P52 · Üst enine kayıt 1 · Z | 2348.4..2438.4 | ±0.10 | 2348.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P52 Z min ve maks, model.faces ile teyit |
| D197 | P53 · Üst enine kayıt 2 · X | 1616.6..1634.6 | ±0.10 | 1616.60..1634.60 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P53 X min ve maks, model.faces ile teyit |
| D198 | P53 · Üst enine kayıt 2 · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P53 Y min ve maks, model.faces ile teyit |
| D199 | P53 · Üst enine kayıt 2 · Z | 2348.4..2438.4 | ±0.10 | 2348.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure P53 Z min ve maks, model.faces ile teyit |
| V0 | Ayrı katı sayısı | 53 | 0 | 53 | 0 | adet | GEÇTİ | SolidCraft inspect.measure, tek kabuklu gövdelerin sayımı |
| V1 | Toplam malzeme hacmi | 463484472.12 | ±0.5% | 463484472.1 | 0.0 | mm³ | GEÇTİ | SolidCraft inspect.measure, gövde hacimleri toplamı (math.fsum) |
| V2 | Dış sınır X | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, tüm X uçlarının alt ve üst sınırı |
| V3 | Dış sınır Y | -76.2..1295.4 | ±0.10 | -76.20..1295.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, tüm Y uçlarının alt ve üst sınırı |
| V4 | Dış sınır Z | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | SolidCraft inspect.measure, tüm Z uçlarının alt ve üst sınırı |
| V5 | Tüm katıların geçerlilik göstergesi | 1 | 0 | 1 | 0 | adet | GEÇTİ | SolidCraft SMLib each_feature ve kapalı katı topolojisi, D35 / V0 tamlığı |

Sonuç: 205 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.
