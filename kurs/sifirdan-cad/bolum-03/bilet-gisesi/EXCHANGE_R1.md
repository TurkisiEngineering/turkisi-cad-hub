# STEP aktarımı · bilet-gisesi · r1

15 Aralık 2026 · step-exchange · Ön tasarım kontrolü

| Kayıt | Değer |
|---|---|
| Kaynak | [bilet-gisesi-r1.sc](bilet-gisesi-r1.sc) · SolidCraft CLI 0.59.0 · program kartı draft |
| Alıcı | [bilet-gisesi-r1.step](bilet-gisesi-r1.step) · build123d 0.14.0 · program kartı draft |
| Dayanak | [Şartname r1](DESIGN_SPEC.md) §4–5 ve R9 · [Ders kararları](girdi/04-ders/kapsam.md) |
| Şema | AP242 · AP242_MANAGED_MODEL_BASED_3D_ENGINEERING_MIM_LF { 1 0 10303 442 1 1 4 } |
| Kaynak SHA-256 | 3b295ce3c5c7896d3bb477b27cd8dd08a22498595a631e8c5f73e65bc8bb86c4 |
| STEP SHA-256 | f46fa70896efdfcfa7cb847ce1dba86ebf6c0b5f71757737c8c43405cdf3e845 |

**Tek gişenin 53 katısı ayrı ve geçerli.** Kaynak ile alıcıda 318 eksen ucu ve bunlardan hesaplanan 159 boy aynı. En büyük parça hacmi farkının mutlak değeri 1E-8 mm³. İçeri alınan gişenin toplam hacmi 463484472.1200001 mm³. Giriş ve servis penceresi açık.

## Dosya ve okuma biçimi

Ders kararı AP214 ve AP242 şemalarına izin veriyor. SolidCraft’ın doğrudan yazdığı AP242 korundu. PMI istenmedi. Tek dosyada bir ürün ve 53 ayrı katı var. Ayrı montaj bileşeni bağlantısı yok. Parametreler ve özellik geçmişi için düzenlenebilir .sc kaynağını kullanın.

- Dışa aktarmadan önce kayıtlı .sc dosyası ayrı bir SolidCraft oturumunda `eval --validation each_feature` ile ölçüldü. 53 özellikte hata ve uyarı yok. Her katıda kapalı ve yönlü tek kabuk, altı düz yüz, 12 kenar, sekiz köşe ve pozitif hacim doğrulandı. Ölçüm dışında kalan açık gövde yok.
- `solidcraft-cli run --in bilet-gisesi-r1.sc --out bilet-gisesi-r1.step --quiet` ile dosya yazıldı. `step_header.py` çıktısında MILLI METRE, 53 MANIFOLD_SOLID_BREP, bir PRODUCT, sıfır NEXT_ASSEMBLY_USAGE_OCCURRENCE ve sıfır SHELL_BASED_SURFACE_MODEL okundu.
- Temiz Python sürecinde `build123d.import_step` ile dosya açıldı. Bileşik şekil ve her bir katı `is_valid` kontrolünden geçti. Her katıda bir kapalı kabuk, altı düz yüz, 12 kenar ve sekiz köşe var. OCCT kabuk kapanışı ve 318 yüzün normalleri tek tek kontrol edildi. `measure.py` içindeki `measure` işleviyle ikinci okuma adet ve dış ölçüleri doğruladı. Aşağıdaki sayılar doğrudan çekirdekten, yuvarlamasız alınmıştır.
- Ana gövdenin ön sol alt köşesi (0, 0, 0). +X sağa, +Y arkaya, +Z yukarı. D1 genişliği 8 ft × 12 inç/ft × 25.4 mm/inç = 2438.4 mm ile eşleşiyor. Taban Z=0 ve üst kuşak Z=2438.4 mm. Ek dönüş, öteleme veya ölçekleme uygulanmadı.

## Aktarım karşılaştırması

Fark aktarılan değerden kaynak değeri çıkarılarak hesaplandı. Adetlerde tam eşitlik, kaynak hacmine göre ±0.1% ve her eksen ucu ile her seçilmiş ölçü için ±0.01 mm kullanıldı. Bunlar dersin STEP eşikleridir. Alt ve üst uçlar ayrı karşılaştırıldı. V1 için iki tarafta da her bir katının ölçülen hacmi `math.fsum` ile toplandı. SolidCraft’ın kendi sıralı toplamı 463484472.1200004 mm³, alıcıdaki `shape.volume` değeri 463484472.1200001 mm³. Sıralı toplam ile hassas toplam arasındaki küçük fark kayan nokta aritmetiğinden kaynaklanıyor.

| büyüklük | kaynak | aktarılan | fark | birim | nasıl ölçüldü | aktarım toleransı |
|---|---|---|---|---|---|---|
| katı sayısı | 53 | 53 | 0 | adet | body_count ve solids() | 0 |
| hacim | 463484472.1200001 | 463484472.1200001 | 0 | mm³ | Katıların volume_mm3 ve volume toplamları | ±0.1% |
| sınır kutusu X | 0.0..2438.4 | 0.0..2438.4 | 0.0 / 0.0 | mm | bbox ve bounding_box() uçları | ±0.01 |
| sınır kutusu Y | -76.2..1295.4 | -76.2..1295.4 | 0.0 / 0.0 | mm | bbox ve bounding_box() uçları | ±0.01 |
| sınır kutusu Z | 0.0..2438.4 | 0.0..2438.4 | 0.0 / 0.0 | mm | bbox ve bounding_box() uçları | ±0.01 |
| Çekirdek toplam hacmi | 463484472.1200004 | 463484472.1200001 | -0.0000003 | mm³ | total.volume_mm3 ve shape.volume | ±0.1% |
| D1 Gövde genişliği | 2438.4 | 2438.4 | 0 | mm | P02.xmax − P01.xmin | ±0.01 |
| D2 Gövde derinliği | 1219.2 | 1219.2 | 0 | mm | P06.ymax − P03.ymin | ±0.01 |
| D3 Toplam yükseklik | 2438.4 | 2438.4 | 0 | mm | P48.zmax − P01.zmin | ±0.01 |
| D4 Alınlık dış derinliği | 1371.6 | 1371.6 | 0 | mm | P45.ymax − P44.ymin | ±0.01 |
| D5 Alınlık ön taşma | 76.19999999999993 | 76.19999999999993 | 0 | mm | P03.ymin − P44.ymin | ±0.01 |
| D6 Alınlık arka taşma | 76.20000000000005 | 76.20000000000005 | 0 | mm | P45.ymax − P06.ymax | ±0.01 |
| D7 Banko ön çıkma | 76.2 | 76.2 | 0 | mm | P03.ymin − P15.ymin | ±0.01 |
| D8 Arka kaplama ve kayıt | 57.15000000000009 | 57.15000000000009 | 0 | mm | P21.ymax − P09.ymin | ±0.01 |
| D9 Taban derinliği | 1276.3500000000001 | 1276.3500000000001 | 0 | mm | P01.ymax − P01.ymin | ±0.01 |
| D10 Giriş ön dolu kesim | 381.0 | 381.0 | 0 | mm | P05.ymax − P03.ymin | ±0.01 |
| D11 Giriş net genişliği | 838.2 | 838.2 | 0 | mm | P09.ymin − P05.ymax | ±0.01 |
| D12 Giriş net yüksekliği | 2014.0 | 2014.0 | 0 | mm | P46.zmin − P01.zmax | ±0.01 |
| D13 Pencere net genişliği | 2095.5 | 2095.5 | 0 | mm | P18.xmin − P17.xmax | ±0.01 |
| D14 Pencere net yüksekliği | 1016.0 | 1016.0 | 0 | mm | P38.zmin − P15.zmax | ±0.01 |
| D15 Banko üst kotu | 1016.0 | 1016.0 | 0 | mm | P15.zmax | ±0.01 |
| D16 Alınlık alt kotu | 2032.0 | 2032.0 | 0 | mm | P38.zmin | ±0.01 |
| D17 Alınlık yüksekliği | 406.4000000000001 | 406.4000000000001 | 0 | mm | P40.zmax − P40.zmin | ±0.01 |
| D18 Ön sol bitiş | 19.05000000000004 | 19.05000000000004 | 0 | mm | P03.xmax − P03.xmin | ±0.01 |
| D19 Ön sağ bitiş | 19.050000000000182 | 19.050000000000182 | 0 | mm | P04.xmax − P04.xmin | ±0.01 |
| D20 Ön sol dikme | 152.4 | 152.4 | 0 | mm | P17.xmax − P17.xmin | ±0.01 |
| D21 Ön sağ dikme | 152.4000000000001 | 152.4000000000001 | 0 | mm | P18.xmax − P18.xmin | ±0.01 |
| D22 Taban kalınlığı | 18.0 | 18.0 | 0 | mm | P01.zmax − P01.zmin | ±0.01 |
| D23 Raf derinliği | 363.0 | 363.0 | 0 | mm | P12.ymax − P12.ymin | ±0.01 |
| D24 Raf üst kotu | 818.0 | 818.0 | 0 | mm | P12.zmax | ±0.01 |
| D25 Raf net yüksekliği | 180.0 | 180.0 | 0 | mm | P14.zmin − P12.zmax | ±0.01 |
| D26 Banko toplam derinliği | 457.2 | 457.2 | 0 | mm | P14.ymax − P15.ymin | ±0.01 |
| D27 Arka kayıttan alınlık dışına pay | 19.049999999999955 | 19.049999999999955 | 0 | mm | P45.ymax − P21.ymax | ±0.01 |
| D28 İç tabla sol genişleme | 1.0500000000000398 | 1.0500000000000398 | 0 | mm | P15.xmin − P14.xmin | ±0.01 |
| D29 İç tabla sağ genişleme | 1.050000000000182 | 1.050000000000182 | 0 | mm | P14.xmax − P15.xmax | ±0.01 |
| D30 Arka dikme sayısı | 5 | 5 | 0 | adet | P21–P25 tam boy düşeyleri say | 0 |
| D31 Arka göz sayısı | 4 | 4 | 0 | adet | Ardışık dikmeler arasında pozitif X aralıklarını say | 0 |
| D32 Yatay arka kayıt sayısı | 12 | 12 | 0 | adet | P26–P37 her kotta dört kayıt, üç kotu topla | 0 |
| D33 Çevre kuşağı parça sayısı | 8 | 8 | 0 | adet | P44–P51 alt ve üst çevrede dörder eleman say | 0 |
| D34 Enine üst kayıt sayısı | 2 | 2 | 0 | adet | P52–P53 iç alanda Y yönlü kayıtları say | 0 |
| D35 Geçerli katı sayısı | 53 | 53 | 0 | adet | Her parçanın geçerlilik sorgusunu ayrı değerlendir, geçerlileri say | 0 |
| D36 Pozitif hacimde kesişen çiftler | 0 | 0 | 0 | adet | 1378 çiftte üç eksende de pozitif örtüşmesi olanları say | 0 |
| D37 Girişe giren parça sayısı | 0 | 0 | 0 | adet | Giriş boşluğuyla pozitif ortak hacmi olan katıları say | 0 |
| D38 Pencereye giren parça sayısı | 0 | 0 | 0 | adet | Servis boşluğuyla pozitif ortak hacmi olan katıları say | 0 |
| D39 Yüz temasıyla bağlı parça grubu | 1 | 1 | 0 | adet | Pozitif alanlı yüz temasları grafiğinde bağlı bileşenleri say | 0 |
| D40 Ön dikme sayısı | 2 | 2 | 0 | adet | P17 ve P18 arasında pencere bırakan iki cephe dikmesini say | 0 |
| Yüz temaslı çift sayısı | 171 | 171 | 0 | adet | İki eksende örtüşme, bir eksende yüz teması | 0 |

**Sonuç** · 47 karşılaştırma satırı izin verilen aktarım sınırları içinde. Her iki modelde ayrıca [şartnamedeki](DESIGN_SPEC.md) D1–D199 ve V0–V5 için 205 ölçümün 205’i `verify_table.py` karşılaştırmasından geçti.

## Açıklıklar ve temaslar

- Her iki tarafta 1378 çiftin üç eksendeki ortak boyları ölçülen prizma uçlarından hesaplandı. İki boy pozitif, üçüncü boy sıfırsa yüz teması sayıldı. 171 temasın parça çiftleri iki modelde aynı. Kenar ve nokta temasları bu sayıya girmiyor. İki tarafta da bütün katılar tek temas grubu oluşturuyor.
- Düzlemlerin sayısal çakışma kontrolünde 1e-9 mm altında kalan aritmetik artıklar sıfır kabul edildi. Ölçülen en büyük artık 8.526512829121202e-14 mm. Ham ölçülere veya aktarım sınırlarına düzeltme uygulanmadı.
- SolidCraft `inspect.interference` işlemi 53 katıdan 188 aday çifti kesişim hesabına aldı. Kontrol edilemeyen çift ve hacim çakışması yok. Alıcıda OCCT `BRepAlgoAPI_Common` ile 1378 çiftin tamamı kesiştirildi. Ortak katı bulunmadı.
- Şartname §5 uyarınca girişin X=0..2420.4, Y=381..1219.2, Z=18..2032 mm ve pencerenin X=171.45..2266.95, Y=−76.2..1219.2, Z=1016..2032 mm iç bölgeleri iki tarafta da 53’er katıyla karşılaştırıldı. Alıcıda bu iki kontrol hacmine ayrıca uygulanan 106 OCCT kesişiminin hiçbiri ortak katı vermedi.

## Parça eşleştirme eki

STEP, parça adlarını MANIFOLD_SOLID_BREP içinde saklıyor. build123d 0.14.0 sürümünde `shape.solids()` ile dönen 53 katının `label` alanı boş. Tablodaki sıra, bu okumada 1’den başlayan alıcı sırasıdır. Farklı bir okumada sıralama değişebileceği için eşleştirmede parça adının yanındaki STEP öğesi ve aşağıdaki eksen uçları kullanılabilir. Renklerin veya katmanların korunması bu kontrolün kapsamı dışında.

Her kaynak parçası için altı koordinat ve üç boyla yalnız bir alıcı katısı bulundu. Her eşleşmede STEP adının bağlı olduğu kapalı kabuğun sekiz köşesi de alıcı katısının köşeleriyle karşılaştırıldı. 53 çiftin her birinde iki modelin tüm uçları eşit olduğu için her aralık bir kez gösteriliyor. Boylar üst uç eksi alt uçtur. İki hacim sütunu da mm³ cinsindendir. Her satırda hacim değişimi ±0.1% ve eksen uçları ile boy değişimleri ±0.01 mm içinde.

| SolidCraft adı | STEP öğesi | Sıra | X (mm) | Y (mm) | Z (mm) | Kaynak hacmi | STEP hacmi | Geçerlilik |
|---|---|---|---|---|---|---|---|---|
| p01-taban-sol | #210 | 48 | 0.0..1219.2 | 0.0..1276.3500000000001 | 0.0..18.0 | 28010266.56 | 28010266.560000006 | İkisi geçerli |
| p02-taban-sag | #376 | 49 | 1219.2..2438.4 | 0.0..1276.3500000000001 | 0.0..18.0 | 28010266.560000006 | 28010266.560000006 | İkisi geçerli |
| p03-bitis-sol | #560 | 50 | 0.0..19.05000000000004 | 0.0..18.0 | 18.0..2032.0 | 690600.6000000013 | 690600.6000000014 | İkisi geçerli |
| p04-bitis-sag | #739 | 51 | 2419.35..2438.4 | 0.0..18.0 | 18.0..2032.0 | 690600.6000000065 | 690600.6000000066 | İkisi geçerli |
| p05-yan-giris | #909 | 52 | 0.0..18.0 | 18.0..381.0 | 18.0..2032.0 | 13159476.0 | 13159476.0 | İkisi geçerli |
| p06-yan-kapali | #1084 | 53 | 2420.4..2438.4 | 18.0..1219.2 | 18.0..2032.0 | 43545902.40000001 | 43545902.4 | İkisi geçerli |
| p07-on-sol | #1263 | 47 | 19.049999999999955..1219.2 | 0.0..18.0 | 18.0..998.0 | 21170646.0 | 21170646.0 | İkisi geçerli |
| p08-on-sag | #1435 | 40 | 1219.2..2419.35 | 0.0..18.0 | 18.0..998.0 | 21170645.999999996 | 21170646.0 | İkisi geçerli |
| p09-arka-sol | #1599 | 41 | 0.0..1219.2 | 1219.2..1237.2 | 18.0..2032.0 | 44198438.400000006 | 44198438.4 | İkisi geçerli |
| p10-arka-sag | #1751 | 42 | 1219.2..2438.4 | 1219.2..1237.2 | 18.0..2032.0 | 44198438.400000006 | 44198438.4 | İkisi geçerli |
| p11-raf-alt-destek | #1926 | 43 | 1210.2..1228.2 | 18.0..381.0 | 18.0..800.0 | 5109588.0 | 5109588.0 | İkisi geçerli |
| p12-raf-alt | #2100 | 44 | 18.0..2420.4 | 18.0..381.0 | 800.0..818.0 | 15697281.600000001 | 15697281.6 | İkisi geçerli |
| p13-raf-ara-destek | #2249 | 45 | 1210.2..1228.2 | 18.0..381.0 | 818.0..998.0 | 1176120.0 | 1176120.0 | İkisi geçerli |
| p14-banko-ic | #2384 | 46 | 18.0..2420.4 | 18.0..381.0 | 998.0..1016.0 | 15697281.600000001 | 15697281.6 | İkisi geçerli |
| p15-banko-burun | #2563 | 38 | 19.05000000000004..2419.35 | -76.2..18.0 | 998.0..1016.0 | 4069948.6799999997 | 4069948.6800000006 | İkisi geçerli |
| p16-banko-kayit | #2735 | 39 | 19.05000000000004..2419.35 | -76.2..-58.2 | 962.0..998.0 | 1555394.4 | 1555394.4 | İkisi geçerli |
| p17-dikme-sol | #2912 | 17 | 19.05000000000004..171.45000000000005 | 0.0..18.0 | 1016.0..2032.0 | 2787091.2 | 2787091.2 | İkisi geçerli |
| p18-dikme-sag | #3080 | 18 | 2266.95..2419.35 | 0.0..18.0 | 1016.0..2032.0 | 2787091.2000000016 | 2787091.2000000016 | İkisi geçerli |
| p19-donus-sol | #3248 | 19 | 153.45000000000005..171.45000000000005 | 18.0..108.0 | 1016.0..2032.0 | 1645920.0 | 1645920.0 | İkisi geçerli |
| p20-donus-sag | #3406 | 20 | 2266.95..2284.95 | 18.0..108.0 | 1016.0..2032.0 | 1645920.0 | 1645920.0 | İkisi geçerli |
| p21-arka-dikme-1 | #3587 | 21 | 0.0..36.0 | 1237.2..1276.3500000000001 | 18.0..2032.0 | 2838531.6000000066 | 2838531.6000000066 | İkisi geçerli |
| p22-arka-dikme-2 | #3750 | 22 | 600.6..636.6 | 1237.2..1276.3500000000001 | 18.0..2032.0 | 2838531.6000000066 | 2838531.6000000066 | İkisi geçerli |
| p23-arka-dikme-3 | #3911 | 23 | 1201.2..1237.2 | 1237.2..1276.3500000000001 | 18.0..2032.0 | 2838531.6000000066 | 2838531.6000000066 | İkisi geçerli |
| p24-arka-dikme-4 | #4046 | 24 | 1801.8000000000002..1837.8000000000002 | 1237.2..1276.3500000000001 | 18.0..2032.0 | 2838531.6000000066 | 2838531.6000000066 | İkisi geçerli |
| p25-arka-dikme-5 | #4177 | 25 | 2402.4..2438.4 | 1237.2..1276.3500000000001 | 18.0..2032.0 | 2838531.6000000066 | 2838531.6000000066 | İkisi geçerli |
| p26-arka-alt-1 | #4355 | 26 | 36.0..600.6 | 1237.2..1276.3500000000001 | 18.0..108.0 | 1989368.1000000047 | 1989368.1000000045 | İkisi geçerli |
| p27-arka-alt-2 | #4512 | 27 | 636.6..1201.2 | 1237.2..1276.3500000000001 | 18.0..108.0 | 1989368.1000000047 | 1989368.1000000047 | İkisi geçerli |
| p28-arka-alt-3 | #4679 | 28 | 1237.2..1801.8000000000002 | 1237.2..1276.3500000000001 | 18.0..108.0 | 1989368.1000000052 | 1989368.1000000052 | İkisi geçerli |
| p29-arka-alt-4 | #4846 | 29 | 1837.8000000000002..2402.4 | 1237.2..1276.3500000000001 | 18.0..108.0 | 1989368.1000000043 | 1989368.1000000045 | İkisi geçerli |
| p30-arka-orta-1 | #4981 | 30 | 36.0..600.6 | 1237.2..1276.3500000000001 | 717.0..807.0 | 1989368.1000000047 | 1989368.1000000045 | İkisi geçerli |
| p31-arka-orta-2 | #5116 | 31 | 636.6..1201.2 | 1237.2..1276.3500000000001 | 717.0..807.0 | 1989368.1000000047 | 1989368.1000000047 | İkisi geçerli |
| p32-arka-orta-3 | #5251 | 32 | 1237.2..1801.8000000000002 | 1237.2..1276.3500000000001 | 717.0..807.0 | 1989368.1000000052 | 1989368.1000000052 | İkisi geçerli |
| p33-arka-orta-4 | #5386 | 33 | 1837.8000000000002..2402.4 | 1237.2..1276.3500000000001 | 717.0..807.0 | 1989368.1000000043 | 1989368.1000000045 | İkisi geçerli |
| p34-arka-ust-1 | #5521 | 34 | 36.0..600.6 | 1237.2..1276.3500000000001 | 1479.0..1569.0 | 1989368.1000000047 | 1989368.1000000045 | İkisi geçerli |
| p35-arka-ust-2 | #5656 | 35 | 636.6..1201.2 | 1237.2..1276.3500000000001 | 1479.0..1569.0 | 1989368.1000000047 | 1989368.1000000047 | İkisi geçerli |
| p36-arka-ust-3 | #5791 | 36 | 1237.2..1801.8000000000002 | 1237.2..1276.3500000000001 | 1479.0..1569.0 | 1989368.1000000052 | 1989368.1000000052 | İkisi geçerli |
| p37-arka-ust-4 | #5926 | 37 | 1837.8000000000002..2402.4 | 1237.2..1276.3500000000001 | 1479.0..1569.0 | 1989368.1000000043 | 1989368.1000000045 | İkisi geçerli |
| p38-tavan-sol | #6110 | 15 | 36.0..1219.2 | -40.19999999999993..1259.4 | 2032.0..2050.0 | 27678360.960000005 | 27678360.959999997 | İkisi geçerli |
| p39-tavan-sag | #6269 | 16 | 1219.2..2402.4 | -40.19999999999993..1259.4 | 2032.0..2050.0 | 27678360.96 | 27678360.959999997 | İkisi geçerli |
| p40-alinlik-on | #6444 | 13 | 18.0..2420.4 | -58.19999999999993..-40.19999999999993 | 2032.0..2438.4 | 17574036.480000004 | 17574036.480000004 | İkisi geçerli |
| p41-alinlik-arka | #6579 | 14 | 18.0..2420.4 | 1259.4..1277.4 | 2032.0..2438.4 | 17574036.480000004 | 17574036.480000004 | İkisi geçerli |
| p42-alinlik-sol | #6742 | 11 | 18.0..36.0 | -40.19999999999993..1259.4 | 2032.0..2438.4 | 9506833.920000004 | 9506833.920000002 | İkisi geçerli |
| p43-alinlik-sag | #6870 | 12 | 2402.4..2420.4 | -40.19999999999993..1259.4 | 2032.0..2438.4 | 9506833.920000004 | 9506833.920000002 | İkisi geçerli |
| p44-kusak-alt-on | #7050 | 9 | 0.0..2438.4 | -76.19999999999993..-58.19999999999993 | 2032.0..2086.0 | 2370124.8000000003 | 2370124.8 | İkisi geçerli |
| p45-kusak-alt-arka | #7192 | 10 | 0.0..2438.4 | 1277.4..1295.4 | 2032.0..2086.0 | 2370124.8000000003 | 2370124.8 | İkisi geçerli |
| p46-kusak-alt-sol | #7359 | 7 | 0.0..18.0 | -58.19999999999993..1277.4 | 2032.0..2086.0 | 1298203.2000000002 | 1298203.2 | İkisi geçerli |
| p47-kusak-alt-sag | #7487 | 8 | 2420.4..2438.4 | -58.19999999999993..1277.4 | 2032.0..2086.0 | 1298203.2000000002 | 1298203.2 | İkisi geçerli |
| p48-kusak-ust-on | #7622 | 5 | 0.0..2438.4 | -76.19999999999993..-58.19999999999993 | 2384.4..2438.4 | 2370124.8000000003 | 2370124.8 | İkisi geçerli |
| p49-kusak-ust-arka | #7757 | 6 | 0.0..2438.4 | 1277.4..1295.4 | 2384.4..2438.4 | 2370124.8000000003 | 2370124.8 | İkisi geçerli |
| p50-kusak-ust-sol | #7888 | 1 | 0.0..18.0 | -58.19999999999993..1277.4 | 2384.4..2438.4 | 1298203.2000000002 | 1298203.1999999997 | İkisi geçerli |
| p51-kusak-ust-sag | #8016 | 2 | 2420.4..2438.4 | -58.19999999999993..1277.4 | 2384.4..2438.4 | 1298203.2000000002 | 1298203.2 | İkisi geçerli |
| p52-ust-enine-1 | #8180 | 3 | 803.8000000000001..821.8000000000001 | -40.19999999999993..1259.4 | 2348.4..2438.4 | 2105352.0000000005 | 2105352.0 | İkisi geçerli |
| p53-ust-enine-2 | #8345 | 4 | 1616.6000000000001..1634.6000000000001 | -40.19999999999993..1259.4 | 2348.4..2438.4 | 2105352.0000000005 | 2105352.0 | İkisi geçerli |

Bu kayıt ön tasarım geometrisinin aktarımını kapsar. Bağımsız çıktı kontrolü ayrıca yapılır. İmalat, müşteri ve kullanım onayı kapsam dışıdır.
