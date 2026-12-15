# Ölçüm raporu · bilet-gisesi · r1

- Program: SolidCraft CLI 0.59.0 (program kartı durumu: draft)
- Model: [bilet-gisesi-r1.sc](bilet-gisesi-r1.sc)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · r1
- Tarih: 2026-12-15
- Hazırlayan: verifier · bağımsız ölçüm
- SHA-256: 3b295ce3c5c7896d3bb477b27cd8dd08a22498595a631e8c5f73e65bc8bb86c4
- Ölçüm verileri: [measured-r1.json](measured-r1.json)

## Geometri ve ölçüm yöntemi

Tek gişenin aynı SHA-256 özetine sahip kopyasını ayrı SolidCraft oturumunda açtım. `--validation each_feature` ile `timeline.compute_all` çalıştırdım. `diagnostics.validation` bu modu doğruladı. `document.inspect` içinde 53 etkin kutu özelliğinin her birini gövde kimliğiyle eşleştirdim. Hesaplama hatası, uyarı, bastırılmış veya geri alınmış özellik yoktu. Birim mm, referans ön sol alt köşe, +Y arkaya ve +Z yukarıdır.

`inspect.measure` her gövde için bir kapalı kabuk, 6 düz yüz, 12 kenar, 8 köşe ve pozitif SMLib hacmi verdi. `model.faces` ile 318 yüzün düzlemselliğini, normalini ve konumunu sınadım. X, Y ve Z doğrultularının her birinde birer karşılıklı yüz çifti var. Yüz noktasının ve alan merkezinin ilgili sınır düzleminden en büyük uzaklığı 4.547e-13 mm. P03 ve P07 arasındaki sayısal farkı ayrıca inceledim.

**Geçerlilik** · V0 ayrı katıları, D35 geçerli katıları sayar. 53 gövdenin 53'ü geçerli olduğundan V5 göstergesi 1. V1'de gövde hacimlerinin duyarlı toplamı 463484472.1200001 mm³, çekirdeğin ardışık toplamı 463484472.1200004 mm³. İki toplam arasındaki fark 2.98e-07 mm³. Malzeme türü kesinleşmediği için kütle hesabı yapılmadı.

## Çakışma ve yüz teması

Her eksende küçük üst sınırdan büyük alt sınırı çıkardım. 1378 çiftten 1190 tanesi en az bir eksende ayrık. `inspect.interference` sorgusunda `skip_within=null` kullanıldı. Çekirdek 188 aday çiftin tamamında kesişim hesabı yaptı. Pozitif ortak hacim, atlanan, dışlanan veya denetlenemeyen çift yoktu.

- 171 çiftte iki eksende pozitif ortak boy ölçtüm. Karşılıklı yüzleri tek tek `inspect.measure` ile eşledim. Her çiftte açı 180.00°, en kısa mesafe 0.00 mm. Diğer 17 çiftin kenar veya nokta temasını bağlantı hesabına katmadım. Yüz teması üzerinden 53 parçanın tamamına tek grupta erişiliyor.
- P03 sağ ve P07 sol düzlemleri için X kutularındaki ortak boy 8.52651e-14 mm. P07 sol yüzünün Y normal bileşeninin mutlak değeri 4.73695e-15. Bu değer ile ölçülen 18.00 mm panel derinliğinin çarpımı aynı artığı veriyor. İki yüz arasında çekirdek mesafesi sıfır ve yalnız bu iki parçaya uygulanan kesişim sorgusunda da çakışma sayısı sıfır. Bu nedenle kayıt yüz temasıdır. Şartname toleransları korunmuştur.
- P01–P02, P07–P08, P09–P10 ve P38–P39 orta ekleri temaslı. P12 rafı P11 ve P13'e, P14 iç tabla P03 ve P04'e, arka kayıtlar P09 veya P10'a değiyor. Üst kuşak ve alınlığın duvarlara bağlantısı aynı temas grubunda.

## Net açıklıklar ve giriş yönü

Ölçülen yüz düzlemlerinden kurulan her açıklık prizmasını tüm katılarla üç eksende karşılaştırdım. Üç ortak boyun aynı anda pozitif olduğu katı sayısı son sütunda. Sınırdaki yüz temasları açıklığı daraltmıyor.

| Durum | X (mm) | Y (mm) | Z (mm) | Boşluğa giren katı |
|---|---|---|---|---|
| Sol giriş · kayıtlı model | 0.00..2420.40 | 381.00..1219.20 | 18.00..2032.00 | 0 |
| Servis penceresi | 171.45..2266.95 | -76.20..1219.20 | 1016.00..2032.00 | 0 |
| Sağ giriş · deneme | 18.00..2438.40 | 381.00..1219.20 | 18.00..2032.00 | 0 |
| Servis penceresi · deneme | 171.45..2266.95 | -76.20..1219.20 | 1016.00..2032.00 | 0 |

P17–P18 ve P19–P20 yüz çiftlerinin ikisinde de doğrudan iç açıklık 2095.50 mm. Sol girişte P05 ile P09 arasındaki yüz mesafesi 838.20 mm. Kopyada bellekte `entry_right=1` denemesinde yalnız P05 ve P06'nın X konumları değişti. Aynı 53 geçerli katı, 171 yüz teması, tek grup ve sıfır çakışma ölçtüm. Kayıtlı `entry_right=0` durumunu yeniden açtığımda tüm `inspect.measure` gövde kayıtları ilk ölçümle birebir eşleşti. Kaynağın SHA-256 özeti değişmedi. İzometrik ve üst `snapshot` görüntülerini de gözden geçirdim.

## Şartnameye göre karşılaştırma

`skills/cad-verify/scripts/verify_table.py` karşılaştırmayı ham değerlerle yaptı. Aralık satırlarında alt ve üst uç farkları ayrı gösterilir.

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Gövde genişliği | 2438.4 | ±0.10 | 2438.40 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P02.xmax − P01.xmin |
| D2 | Gövde derinliği | 1219.2 | ±0.10 | 1219.20 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P06.ymax − P03.ymin |
| D3 | Toplam yükseklik | 2438.4 | ±0.10 | 2438.40 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P48.zmax − P01.zmin |
| D4 | Alınlık dış derinliği | 1371.6 | ±0.10 | 1371.60 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P45.ymax − P44.ymin |
| D5 | Alınlık ön taşma | 76.2 | ±0.10 | 76.20 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P03.ymin − P44.ymin |
| D6 | Alınlık arka taşma | 76.2 | ±0.10 | 76.20 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P45.ymax − P06.ymax |
| D7 | Banko ön çıkma | 76.2 | ±0.10 | 76.20 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P03.ymin − P15.ymin |
| D8 | Arka kaplama ve kayıt | 57.15 | ±0.10 | 57.15 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P21.ymax − P09.ymin |
| D9 | Taban derinliği | 1276.35 | ±0.10 | 1276.35 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P01.ymax − P01.ymin |
| D10 | Giriş ön dolu kesim | 381 | ±0.10 | 381.00 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P05.ymax − P03.ymin |
| D11 | Giriş net genişliği | 838.2 | ±0.10 | 838.20 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P09.ymin − P05.ymax |
| D12 | Giriş net yüksekliği | 2014 | ±0.10 | 2014.00 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P46.zmin − P01.zmax |
| D13 | Pencere net genişliği | 2095.5 | ±0.10 | 2095.50 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P18.xmin − P17.xmax |
| D14 | Pencere net yüksekliği | 1016 | ±0.10 | 1016.00 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P38.zmin − P15.zmax |
| D15 | Banko üst kotu | 1016 | ±0.10 | 1016.00 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P15.zmax |
| D16 | Alınlık alt kotu | 2032 | ±0.10 | 2032.00 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P38.zmin |
| D17 | Alınlık yüksekliği | 406.4 | ±0.10 | 406.40 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P40.zmax − P40.zmin |
| D18 | Ön sol bitiş | 19.05 | ±0.10 | 19.05 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P03.xmax − P03.xmin |
| D19 | Ön sağ bitiş | 19.05 | ±0.10 | 19.05 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P04.xmax − P04.xmin |
| D20 | Ön sol dikme | 152.4 | ±0.10 | 152.40 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P17.xmax − P17.xmin |
| D21 | Ön sağ dikme | 152.4 | ±0.10 | 152.40 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P18.xmax − P18.xmin |
| D22 | Taban kalınlığı | 18 | ±0.10 | 18.00 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P01.zmax − P01.zmin |
| D23 | Raf derinliği | 363 | ±0.10 | 363.00 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P12.ymax − P12.ymin |
| D24 | Raf üst kotu | 818 | ±0.10 | 818.00 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P12.zmax |
| D25 | Raf net yüksekliği | 180 | ±0.10 | 180.00 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P14.zmin − P12.zmax |
| D26 | Banko toplam derinliği | 457.2 | ±0.10 | 457.20 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P14.ymax − P15.ymin |
| D27 | Arka kayıttan alınlık dışına pay | 19.05 | ±0.10 | 19.05 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P45.ymax − P21.ymax |
| D28 | İç tabla sol genişleme | 1.05 | ±0.10 | 1.05 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P15.xmin − P14.xmin |
| D29 | İç tabla sağ genişleme | 1.05 | ±0.10 | 1.05 | 0.00 | mm | GEÇTİ | inspect.measure bbox · P14.xmax − P15.xmax |
| D30 | Arka dikme sayısı | 5 | 0 | 5 | 0 | adet | GEÇTİ | P09 arka yüzünde başlayan ve P09 ile aynı Z aralığında kalan tam boy gövdeler |
| D31 | Arka göz sayısı | 4 | 0 | 4 | 0 | adet | GEÇTİ | X sırasındaki tam boy arka dikmelerin arasında kalan pozitif aralıklar |
| D32 | Yatay arka kayıt sayısı | 12 | 0 | 12 | 0 | adet | GEÇTİ | Arka dikmelerle aynı Y aralığında her gözü enine dolduran gövdeler · Z sıraları [4, 4, 4] |
| D33 | Çevre kuşağı parça sayısı | 8 | 0 | 8 | 0 | adet | GEÇTİ | Alınlıkta toplam X sınırlarına erişen yatay dış kuşaklar · Z sıraları [4, 4] |
| D34 | Enine üst kayıt sayısı | 2 | 0 | 2 | 0 | adet | GEÇTİ | Üst kota erişen, tavanı Y boyunca geçen ve yan alınlıklar arasında kalan iç kayıtlar |
| D35 | Geçerli katı sayısı | 53 | 0 | 53 | 0 | adet | GEÇTİ | each_feature ile gövde başına çekirdek kontrolü, timeline ve inspect.measure kabukları, model.faces normalleri |
| D36 | Pozitif hacimde kesişen çiftler | 0 | 0 | 0 | 0 | adet | GEÇTİ | 1378 çiftte XYZ ortak boyları ve inspect.interference, skip_within=null |
| D37 | Girişe giren parça sayısı | 0 | 0 | 0 | 0 | adet | GEÇTİ | P05–P06, P05–P09 ve P01–P46 ile sınırlanan geçiş prizmasında tüm katıların XYZ kesişimleri |
| D38 | Pencereye giren parça sayısı | 0 | 0 | 0 | 0 | adet | GEÇTİ | P17–P18, P15–P09 ve P15–P38 ile sınırlanan servis prizmasında tüm katıların XYZ kesişimleri |
| D39 | Yüz temasıyla bağlı parça grubu | 1 | 0 | 1 | 0 | adet | GEÇTİ | 171 pozitif alanlı karşılıklı yüz çiftinde inspect.measure ile sıfır mesafe ve bağlı bileşen taraması |
| D40 | Ön dikme sayısı | 2 | 0 | 2 | 0 | adet | GEÇTİ | P03 ile aynı Y aralığında ve pencerenin tam yüksekliğindeki cephe dikmeleri |
| D41 | P01 · Taban sol · X | 0..1219.2 | ±0.10 | 0.00..1219.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P01 bbox X min..max, model.faces düzlem kontrolü |
| D42 | P01 · Taban sol · Y | 0..1276.35 | ±0.10 | 0.00..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P01 bbox Y min..max, model.faces düzlem kontrolü |
| D43 | P01 · Taban sol · Z | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P01 bbox Z min..max, model.faces düzlem kontrolü |
| D44 | P02 · Taban sağ · X | 1219.2..2438.4 | ±0.10 | 1219.20..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P02 bbox X min..max, model.faces düzlem kontrolü |
| D45 | P02 · Taban sağ · Y | 0..1276.35 | ±0.10 | 0.00..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P02 bbox Y min..max, model.faces düzlem kontrolü |
| D46 | P02 · Taban sağ · Z | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P02 bbox Z min..max, model.faces düzlem kontrolü |
| D47 | P03 · Ön bitiş sol · X | 0..19.05 | ±0.10 | 0.00..19.05 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P03 bbox X min..max, model.faces düzlem kontrolü |
| D48 | P03 · Ön bitiş sol · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P03 bbox Y min..max, model.faces düzlem kontrolü |
| D49 | P03 · Ön bitiş sol · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P03 bbox Z min..max, model.faces düzlem kontrolü |
| D50 | P04 · Ön bitiş sağ · X | 2419.35..2438.4 | ±0.10 | 2419.35..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P04 bbox X min..max, model.faces düzlem kontrolü |
| D51 | P04 · Ön bitiş sağ · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P04 bbox Y min..max, model.faces düzlem kontrolü |
| D52 | P04 · Ön bitiş sağ · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P04 bbox Z min..max, model.faces düzlem kontrolü |
| D53 | P05 · Giriş yanı · X | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P05 bbox X min..max, model.faces düzlem kontrolü |
| D54 | P05 · Giriş yanı · Y | 18..381 | ±0.10 | 18.00..381.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P05 bbox Y min..max, model.faces düzlem kontrolü |
| D55 | P05 · Giriş yanı · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P05 bbox Z min..max, model.faces düzlem kontrolü |
| D56 | P06 · Kapalı yan · X | 2420.4..2438.4 | ±0.10 | 2420.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P06 bbox X min..max, model.faces düzlem kontrolü |
| D57 | P06 · Kapalı yan · Y | 18..1219.2 | ±0.10 | 18.00..1219.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P06 bbox Y min..max, model.faces düzlem kontrolü |
| D58 | P06 · Kapalı yan · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P06 bbox Z min..max, model.faces düzlem kontrolü |
| D59 | P07 · Ön panel sol · X | 19.05..1219.2 | ±0.10 | 19.05..1219.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P07 bbox X min..max, model.faces düzlem kontrolü |
| D60 | P07 · Ön panel sol · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P07 bbox Y min..max, model.faces düzlem kontrolü |
| D61 | P07 · Ön panel sol · Z | 18..998 | ±0.10 | 18.00..998.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P07 bbox Z min..max, model.faces düzlem kontrolü |
| D62 | P08 · Ön panel sağ · X | 1219.2..2419.35 | ±0.10 | 1219.20..2419.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P08 bbox X min..max, model.faces düzlem kontrolü |
| D63 | P08 · Ön panel sağ · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P08 bbox Y min..max, model.faces düzlem kontrolü |
| D64 | P08 · Ön panel sağ · Z | 18..998 | ±0.10 | 18.00..998.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P08 bbox Z min..max, model.faces düzlem kontrolü |
| D65 | P09 · Arka panel sol · X | 0..1219.2 | ±0.10 | 0.00..1219.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P09 bbox X min..max, model.faces düzlem kontrolü |
| D66 | P09 · Arka panel sol · Y | 1219.2..1237.2 | ±0.10 | 1219.20..1237.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P09 bbox Y min..max, model.faces düzlem kontrolü |
| D67 | P09 · Arka panel sol · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P09 bbox Z min..max, model.faces düzlem kontrolü |
| D68 | P10 · Arka panel sağ · X | 1219.2..2438.4 | ±0.10 | 1219.20..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P10 bbox X min..max, model.faces düzlem kontrolü |
| D69 | P10 · Arka panel sağ · Y | 1219.2..1237.2 | ±0.10 | 1219.20..1237.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P10 bbox Y min..max, model.faces düzlem kontrolü |
| D70 | P10 · Arka panel sağ · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P10 bbox Z min..max, model.faces düzlem kontrolü |
| D71 | P11 · Raf altı orta destek · X | 1210.2..1228.2 | ±0.10 | 1210.20..1228.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P11 bbox X min..max, model.faces düzlem kontrolü |
| D72 | P11 · Raf altı orta destek · Y | 18..381 | ±0.10 | 18.00..381.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P11 bbox Y min..max, model.faces düzlem kontrolü |
| D73 | P11 · Raf altı orta destek · Z | 18..800 | ±0.10 | 18.00..800.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P11 bbox Z min..max, model.faces düzlem kontrolü |
| D74 | P12 · Alt raf · X | 18..2420.4 | ±0.10 | 18.00..2420.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P12 bbox X min..max, model.faces düzlem kontrolü |
| D75 | P12 · Alt raf · Y | 18..381 | ±0.10 | 18.00..381.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P12 bbox Y min..max, model.faces düzlem kontrolü |
| D76 | P12 · Alt raf · Z | 800..818 | ±0.10 | 800.00..818.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P12 bbox Z min..max, model.faces düzlem kontrolü |
| D77 | P13 · Raf üstü orta destek · X | 1210.2..1228.2 | ±0.10 | 1210.20..1228.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P13 bbox X min..max, model.faces düzlem kontrolü |
| D78 | P13 · Raf üstü orta destek · Y | 18..381 | ±0.10 | 18.00..381.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P13 bbox Y min..max, model.faces düzlem kontrolü |
| D79 | P13 · Raf üstü orta destek · Z | 818..998 | ±0.10 | 818.00..998.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P13 bbox Z min..max, model.faces düzlem kontrolü |
| D80 | P14 · Banko iç tabla · X | 18..2420.4 | ±0.10 | 18.00..2420.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P14 bbox X min..max, model.faces düzlem kontrolü |
| D81 | P14 · Banko iç tabla · Y | 18..381 | ±0.10 | 18.00..381.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P14 bbox Y min..max, model.faces düzlem kontrolü |
| D82 | P14 · Banko iç tabla · Z | 998..1016 | ±0.10 | 998.00..1016.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P14 bbox Z min..max, model.faces düzlem kontrolü |
| D83 | P15 · Banko ön tabla · X | 19.05..2419.35 | ±0.10 | 19.05..2419.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P15 bbox X min..max, model.faces düzlem kontrolü |
| D84 | P15 · Banko ön tabla · Y | -76.2..18 | ±0.10 | -76.20..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P15 bbox Y min..max, model.faces düzlem kontrolü |
| D85 | P15 · Banko ön tabla · Z | 998..1016 | ±0.10 | 998.00..1016.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P15 bbox Z min..max, model.faces düzlem kontrolü |
| D86 | P16 · Banko ön kayıt · X | 19.05..2419.35 | ±0.10 | 19.05..2419.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P16 bbox X min..max, model.faces düzlem kontrolü |
| D87 | P16 · Banko ön kayıt · Y | -76.2..-58.2 | ±0.10 | -76.20..-58.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P16 bbox Y min..max, model.faces düzlem kontrolü |
| D88 | P16 · Banko ön kayıt · Z | 962..998 | ±0.10 | 962.00..998.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P16 bbox Z min..max, model.faces düzlem kontrolü |
| D89 | P17 · Ön dikme sol · X | 19.05..171.45 | ±0.10 | 19.05..171.45 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P17 bbox X min..max, model.faces düzlem kontrolü |
| D90 | P17 · Ön dikme sol · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P17 bbox Y min..max, model.faces düzlem kontrolü |
| D91 | P17 · Ön dikme sol · Z | 1016..2032 | ±0.10 | 1016.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P17 bbox Z min..max, model.faces düzlem kontrolü |
| D92 | P18 · Ön dikme sağ · X | 2266.95..2419.35 | ±0.10 | 2266.95..2419.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P18 bbox X min..max, model.faces düzlem kontrolü |
| D93 | P18 · Ön dikme sağ · Y | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P18 bbox Y min..max, model.faces düzlem kontrolü |
| D94 | P18 · Ön dikme sağ · Z | 1016..2032 | ±0.10 | 1016.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P18 bbox Z min..max, model.faces düzlem kontrolü |
| D95 | P19 · Dikme dönüşü sol · X | 153.45..171.45 | ±0.10 | 153.45..171.45 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P19 bbox X min..max, model.faces düzlem kontrolü |
| D96 | P19 · Dikme dönüşü sol · Y | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P19 bbox Y min..max, model.faces düzlem kontrolü |
| D97 | P19 · Dikme dönüşü sol · Z | 1016..2032 | ±0.10 | 1016.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P19 bbox Z min..max, model.faces düzlem kontrolü |
| D98 | P20 · Dikme dönüşü sağ · X | 2266.95..2284.95 | ±0.10 | 2266.95..2284.95 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P20 bbox X min..max, model.faces düzlem kontrolü |
| D99 | P20 · Dikme dönüşü sağ · Y | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P20 bbox Y min..max, model.faces düzlem kontrolü |
| D100 | P20 · Dikme dönüşü sağ · Z | 1016..2032 | ±0.10 | 1016.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P20 bbox Z min..max, model.faces düzlem kontrolü |
| D101 | P21 · Arka dikme 1 · X | 0..36 | ±0.10 | 0.00..36.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P21 bbox X min..max, model.faces düzlem kontrolü |
| D102 | P21 · Arka dikme 1 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P21 bbox Y min..max, model.faces düzlem kontrolü |
| D103 | P21 · Arka dikme 1 · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P21 bbox Z min..max, model.faces düzlem kontrolü |
| D104 | P22 · Arka dikme 2 · X | 600.6..636.6 | ±0.10 | 600.60..636.60 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P22 bbox X min..max, model.faces düzlem kontrolü |
| D105 | P22 · Arka dikme 2 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P22 bbox Y min..max, model.faces düzlem kontrolü |
| D106 | P22 · Arka dikme 2 · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P22 bbox Z min..max, model.faces düzlem kontrolü |
| D107 | P23 · Arka dikme 3 · X | 1201.2..1237.2 | ±0.10 | 1201.20..1237.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P23 bbox X min..max, model.faces düzlem kontrolü |
| D108 | P23 · Arka dikme 3 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P23 bbox Y min..max, model.faces düzlem kontrolü |
| D109 | P23 · Arka dikme 3 · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P23 bbox Z min..max, model.faces düzlem kontrolü |
| D110 | P24 · Arka dikme 4 · X | 1801.8..1837.8 | ±0.10 | 1801.80..1837.80 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P24 bbox X min..max, model.faces düzlem kontrolü |
| D111 | P24 · Arka dikme 4 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P24 bbox Y min..max, model.faces düzlem kontrolü |
| D112 | P24 · Arka dikme 4 · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P24 bbox Z min..max, model.faces düzlem kontrolü |
| D113 | P25 · Arka dikme 5 · X | 2402.4..2438.4 | ±0.10 | 2402.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P25 bbox X min..max, model.faces düzlem kontrolü |
| D114 | P25 · Arka dikme 5 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P25 bbox Y min..max, model.faces düzlem kontrolü |
| D115 | P25 · Arka dikme 5 · Z | 18..2032 | ±0.10 | 18.00..2032.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P25 bbox Z min..max, model.faces düzlem kontrolü |
| D116 | P26 · Arka alt kayıt 1 · X | 36..600.6 | ±0.10 | 36.00..600.60 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P26 bbox X min..max, model.faces düzlem kontrolü |
| D117 | P26 · Arka alt kayıt 1 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P26 bbox Y min..max, model.faces düzlem kontrolü |
| D118 | P26 · Arka alt kayıt 1 · Z | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P26 bbox Z min..max, model.faces düzlem kontrolü |
| D119 | P27 · Arka alt kayıt 2 · X | 636.6..1201.2 | ±0.10 | 636.60..1201.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P27 bbox X min..max, model.faces düzlem kontrolü |
| D120 | P27 · Arka alt kayıt 2 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P27 bbox Y min..max, model.faces düzlem kontrolü |
| D121 | P27 · Arka alt kayıt 2 · Z | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P27 bbox Z min..max, model.faces düzlem kontrolü |
| D122 | P28 · Arka alt kayıt 3 · X | 1237.2..1801.8 | ±0.10 | 1237.20..1801.80 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P28 bbox X min..max, model.faces düzlem kontrolü |
| D123 | P28 · Arka alt kayıt 3 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P28 bbox Y min..max, model.faces düzlem kontrolü |
| D124 | P28 · Arka alt kayıt 3 · Z | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P28 bbox Z min..max, model.faces düzlem kontrolü |
| D125 | P29 · Arka alt kayıt 4 · X | 1837.8..2402.4 | ±0.10 | 1837.80..2402.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P29 bbox X min..max, model.faces düzlem kontrolü |
| D126 | P29 · Arka alt kayıt 4 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P29 bbox Y min..max, model.faces düzlem kontrolü |
| D127 | P29 · Arka alt kayıt 4 · Z | 18..108 | ±0.10 | 18.00..108.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P29 bbox Z min..max, model.faces düzlem kontrolü |
| D128 | P30 · Arka orta kayıt 1 · X | 36..600.6 | ±0.10 | 36.00..600.60 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P30 bbox X min..max, model.faces düzlem kontrolü |
| D129 | P30 · Arka orta kayıt 1 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P30 bbox Y min..max, model.faces düzlem kontrolü |
| D130 | P30 · Arka orta kayıt 1 · Z | 717..807 | ±0.10 | 717.00..807.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P30 bbox Z min..max, model.faces düzlem kontrolü |
| D131 | P31 · Arka orta kayıt 2 · X | 636.6..1201.2 | ±0.10 | 636.60..1201.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P31 bbox X min..max, model.faces düzlem kontrolü |
| D132 | P31 · Arka orta kayıt 2 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P31 bbox Y min..max, model.faces düzlem kontrolü |
| D133 | P31 · Arka orta kayıt 2 · Z | 717..807 | ±0.10 | 717.00..807.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P31 bbox Z min..max, model.faces düzlem kontrolü |
| D134 | P32 · Arka orta kayıt 3 · X | 1237.2..1801.8 | ±0.10 | 1237.20..1801.80 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P32 bbox X min..max, model.faces düzlem kontrolü |
| D135 | P32 · Arka orta kayıt 3 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P32 bbox Y min..max, model.faces düzlem kontrolü |
| D136 | P32 · Arka orta kayıt 3 · Z | 717..807 | ±0.10 | 717.00..807.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P32 bbox Z min..max, model.faces düzlem kontrolü |
| D137 | P33 · Arka orta kayıt 4 · X | 1837.8..2402.4 | ±0.10 | 1837.80..2402.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P33 bbox X min..max, model.faces düzlem kontrolü |
| D138 | P33 · Arka orta kayıt 4 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P33 bbox Y min..max, model.faces düzlem kontrolü |
| D139 | P33 · Arka orta kayıt 4 · Z | 717..807 | ±0.10 | 717.00..807.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P33 bbox Z min..max, model.faces düzlem kontrolü |
| D140 | P34 · Arka üst kayıt 1 · X | 36..600.6 | ±0.10 | 36.00..600.60 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P34 bbox X min..max, model.faces düzlem kontrolü |
| D141 | P34 · Arka üst kayıt 1 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P34 bbox Y min..max, model.faces düzlem kontrolü |
| D142 | P34 · Arka üst kayıt 1 · Z | 1479..1569 | ±0.10 | 1479.00..1569.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P34 bbox Z min..max, model.faces düzlem kontrolü |
| D143 | P35 · Arka üst kayıt 2 · X | 636.6..1201.2 | ±0.10 | 636.60..1201.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P35 bbox X min..max, model.faces düzlem kontrolü |
| D144 | P35 · Arka üst kayıt 2 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P35 bbox Y min..max, model.faces düzlem kontrolü |
| D145 | P35 · Arka üst kayıt 2 · Z | 1479..1569 | ±0.10 | 1479.00..1569.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P35 bbox Z min..max, model.faces düzlem kontrolü |
| D146 | P36 · Arka üst kayıt 3 · X | 1237.2..1801.8 | ±0.10 | 1237.20..1801.80 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P36 bbox X min..max, model.faces düzlem kontrolü |
| D147 | P36 · Arka üst kayıt 3 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P36 bbox Y min..max, model.faces düzlem kontrolü |
| D148 | P36 · Arka üst kayıt 3 · Z | 1479..1569 | ±0.10 | 1479.00..1569.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P36 bbox Z min..max, model.faces düzlem kontrolü |
| D149 | P37 · Arka üst kayıt 4 · X | 1837.8..2402.4 | ±0.10 | 1837.80..2402.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P37 bbox X min..max, model.faces düzlem kontrolü |
| D150 | P37 · Arka üst kayıt 4 · Y | 1237.2..1276.35 | ±0.10 | 1237.20..1276.35 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P37 bbox Y min..max, model.faces düzlem kontrolü |
| D151 | P37 · Arka üst kayıt 4 · Z | 1479..1569 | ±0.10 | 1479.00..1569.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P37 bbox Z min..max, model.faces düzlem kontrolü |
| D152 | P38 · Tavan sol · X | 36..1219.2 | ±0.10 | 36.00..1219.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P38 bbox X min..max, model.faces düzlem kontrolü |
| D153 | P38 · Tavan sol · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P38 bbox Y min..max, model.faces düzlem kontrolü |
| D154 | P38 · Tavan sol · Z | 2032..2050 | ±0.10 | 2032.00..2050.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P38 bbox Z min..max, model.faces düzlem kontrolü |
| D155 | P39 · Tavan sağ · X | 1219.2..2402.4 | ±0.10 | 1219.20..2402.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P39 bbox X min..max, model.faces düzlem kontrolü |
| D156 | P39 · Tavan sağ · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P39 bbox Y min..max, model.faces düzlem kontrolü |
| D157 | P39 · Tavan sağ · Z | 2032..2050 | ±0.10 | 2032.00..2050.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P39 bbox Z min..max, model.faces düzlem kontrolü |
| D158 | P40 · Alınlık ön · X | 18..2420.4 | ±0.10 | 18.00..2420.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P40 bbox X min..max, model.faces düzlem kontrolü |
| D159 | P40 · Alınlık ön · Y | -58.2..-40.2 | ±0.10 | -58.20..-40.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P40 bbox Y min..max, model.faces düzlem kontrolü |
| D160 | P40 · Alınlık ön · Z | 2032..2438.4 | ±0.10 | 2032.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P40 bbox Z min..max, model.faces düzlem kontrolü |
| D161 | P41 · Alınlık arka · X | 18..2420.4 | ±0.10 | 18.00..2420.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P41 bbox X min..max, model.faces düzlem kontrolü |
| D162 | P41 · Alınlık arka · Y | 1259.4..1277.4 | ±0.10 | 1259.40..1277.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P41 bbox Y min..max, model.faces düzlem kontrolü |
| D163 | P41 · Alınlık arka · Z | 2032..2438.4 | ±0.10 | 2032.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P41 bbox Z min..max, model.faces düzlem kontrolü |
| D164 | P42 · Alınlık sol · X | 18..36 | ±0.10 | 18.00..36.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P42 bbox X min..max, model.faces düzlem kontrolü |
| D165 | P42 · Alınlık sol · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P42 bbox Y min..max, model.faces düzlem kontrolü |
| D166 | P42 · Alınlık sol · Z | 2032..2438.4 | ±0.10 | 2032.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P42 bbox Z min..max, model.faces düzlem kontrolü |
| D167 | P43 · Alınlık sağ · X | 2402.4..2420.4 | ±0.10 | 2402.40..2420.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P43 bbox X min..max, model.faces düzlem kontrolü |
| D168 | P43 · Alınlık sağ · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P43 bbox Y min..max, model.faces düzlem kontrolü |
| D169 | P43 · Alınlık sağ · Z | 2032..2438.4 | ±0.10 | 2032.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P43 bbox Z min..max, model.faces düzlem kontrolü |
| D170 | P44 · Alt kuşak ön · X | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P44 bbox X min..max, model.faces düzlem kontrolü |
| D171 | P44 · Alt kuşak ön · Y | -76.2..-58.2 | ±0.10 | -76.20..-58.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P44 bbox Y min..max, model.faces düzlem kontrolü |
| D172 | P44 · Alt kuşak ön · Z | 2032..2086 | ±0.10 | 2032.00..2086.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P44 bbox Z min..max, model.faces düzlem kontrolü |
| D173 | P45 · Alt kuşak arka · X | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P45 bbox X min..max, model.faces düzlem kontrolü |
| D174 | P45 · Alt kuşak arka · Y | 1277.4..1295.4 | ±0.10 | 1277.40..1295.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P45 bbox Y min..max, model.faces düzlem kontrolü |
| D175 | P45 · Alt kuşak arka · Z | 2032..2086 | ±0.10 | 2032.00..2086.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P45 bbox Z min..max, model.faces düzlem kontrolü |
| D176 | P46 · Alt kuşak sol · X | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P46 bbox X min..max, model.faces düzlem kontrolü |
| D177 | P46 · Alt kuşak sol · Y | -58.2..1277.4 | ±0.10 | -58.20..1277.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P46 bbox Y min..max, model.faces düzlem kontrolü |
| D178 | P46 · Alt kuşak sol · Z | 2032..2086 | ±0.10 | 2032.00..2086.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P46 bbox Z min..max, model.faces düzlem kontrolü |
| D179 | P47 · Alt kuşak sağ · X | 2420.4..2438.4 | ±0.10 | 2420.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P47 bbox X min..max, model.faces düzlem kontrolü |
| D180 | P47 · Alt kuşak sağ · Y | -58.2..1277.4 | ±0.10 | -58.20..1277.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P47 bbox Y min..max, model.faces düzlem kontrolü |
| D181 | P47 · Alt kuşak sağ · Z | 2032..2086 | ±0.10 | 2032.00..2086.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P47 bbox Z min..max, model.faces düzlem kontrolü |
| D182 | P48 · Üst kuşak ön · X | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P48 bbox X min..max, model.faces düzlem kontrolü |
| D183 | P48 · Üst kuşak ön · Y | -76.2..-58.2 | ±0.10 | -76.20..-58.20 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P48 bbox Y min..max, model.faces düzlem kontrolü |
| D184 | P48 · Üst kuşak ön · Z | 2384.4..2438.4 | ±0.10 | 2384.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P48 bbox Z min..max, model.faces düzlem kontrolü |
| D185 | P49 · Üst kuşak arka · X | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P49 bbox X min..max, model.faces düzlem kontrolü |
| D186 | P49 · Üst kuşak arka · Y | 1277.4..1295.4 | ±0.10 | 1277.40..1295.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P49 bbox Y min..max, model.faces düzlem kontrolü |
| D187 | P49 · Üst kuşak arka · Z | 2384.4..2438.4 | ±0.10 | 2384.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P49 bbox Z min..max, model.faces düzlem kontrolü |
| D188 | P50 · Üst kuşak sol · X | 0..18 | ±0.10 | 0.00..18.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P50 bbox X min..max, model.faces düzlem kontrolü |
| D189 | P50 · Üst kuşak sol · Y | -58.2..1277.4 | ±0.10 | -58.20..1277.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P50 bbox Y min..max, model.faces düzlem kontrolü |
| D190 | P50 · Üst kuşak sol · Z | 2384.4..2438.4 | ±0.10 | 2384.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P50 bbox Z min..max, model.faces düzlem kontrolü |
| D191 | P51 · Üst kuşak sağ · X | 2420.4..2438.4 | ±0.10 | 2420.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P51 bbox X min..max, model.faces düzlem kontrolü |
| D192 | P51 · Üst kuşak sağ · Y | -58.2..1277.4 | ±0.10 | -58.20..1277.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P51 bbox Y min..max, model.faces düzlem kontrolü |
| D193 | P51 · Üst kuşak sağ · Z | 2384.4..2438.4 | ±0.10 | 2384.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P51 bbox Z min..max, model.faces düzlem kontrolü |
| D194 | P52 · Üst enine kayıt 1 · X | 803.8..821.8 | ±0.10 | 803.80..821.80 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P52 bbox X min..max, model.faces düzlem kontrolü |
| D195 | P52 · Üst enine kayıt 1 · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P52 bbox Y min..max, model.faces düzlem kontrolü |
| D196 | P52 · Üst enine kayıt 1 · Z | 2348.4..2438.4 | ±0.10 | 2348.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P52 bbox Z min..max, model.faces düzlem kontrolü |
| D197 | P53 · Üst enine kayıt 2 · X | 1616.6..1634.6 | ±0.10 | 1616.60..1634.60 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P53 bbox X min..max, model.faces düzlem kontrolü |
| D198 | P53 · Üst enine kayıt 2 · Y | -40.2..1259.4 | ±0.10 | -40.20..1259.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P53 bbox Y min..max, model.faces düzlem kontrolü |
| D199 | P53 · Üst enine kayıt 2 · Z | 2348.4..2438.4 | ±0.10 | 2348.40..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · P53 bbox Z min..max, model.faces düzlem kontrolü |
| V0 | Ayrı katı sayısı | 53 | 0 | 53 | 0 | adet | GEÇTİ | SolidCraft inspect.measure · kapalı, tek kabuklu ve pozitif hacimli gövdeler |
| V1 | Toplam malzeme hacmi | 463484472.12 | ±0.5% | 463484472.1 | 0.0 | mm³ | GEÇTİ | SMLib inspect.measure · her gövdenin volume_mm3 değerleri math.fsum ile toplandı |
| V2 | Dış sınır X | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · tüm gövdelerde X minimumu ve maksimumu |
| V3 | Dış sınır Y | -76.2..1295.4 | ±0.10 | -76.20..1295.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · tüm gövdelerde Y minimumu ve maksimumu |
| V4 | Dış sınır Z | 0..2438.4 | ±0.10 | 0.00..2438.40 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure · tüm gövdelerde Z minimumu ve maksimumu |
| V5 | Tüm katıların geçerlilik göstergesi | 1 | 0 | 1 | 0 | adet | GEÇTİ | each_feature + timeline.compute_all ve gövde başına tek kapalı kabuk, hacim, altı eksenel yüz · D35 ile kıyas |

Sonuç: 205 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

## Ek · Her parçanın boy ve hacim kontrolü

Aşağıdaki X, Y ve Z boylarını her gövdenin ölçülen üst ve alt eksen uçlarından çıkardım. Hacimler SMLib ölçümleridir. Farklar, bu değerlerden şartname §5'teki parça nominali çıkarılarak hesaplandı. 159 boyun tamamı ±0.10 mm ve 53 hacmin tamamı ±0.5% içinde. Mutlak farkların en büyüğü boylarda 3.0E-13 mm, hacimlerde 1.0E-8 mm³. Aşağıdaki ek kontroller ana tablonun satır sayısına eklenmedi.

| Kod | X (mm) | Y (mm) | Z (mm) | ΔX (mm) | ΔY (mm) | ΔZ (mm) | Hacim (mm³) | ΔV (mm³) |
|---|---|---|---|---|---|---|---|---|
| P01 | 1219.20 | 1276.35 | 18.00 | 0.00 | 0.00 | 0.00 | 28010266.6 | 0.0 |
| P02 | 1219.20 | 1276.35 | 18.00 | 0.00 | 0.00 | 0.00 | 28010266.6 | 0.0 |
| P03 | 19.05 | 18.00 | 2014.00 | 0.00 | 0.00 | 0.00 | 690600.6 | 0.0 |
| P04 | 19.05 | 18.00 | 2014.00 | 0.00 | 0.00 | 0.00 | 690600.6 | 0.0 |
| P05 | 18.00 | 363.00 | 2014.00 | 0.00 | 0.00 | 0.00 | 13159476.0 | 0.0 |
| P06 | 18.00 | 1201.20 | 2014.00 | 0.00 | 0.00 | 0.00 | 43545902.4 | 0.0 |
| P07 | 1200.15 | 18.00 | 980.00 | 0.00 | 0.00 | 0.00 | 21170646.0 | 0.0 |
| P08 | 1200.15 | 18.00 | 980.00 | 0.00 | 0.00 | 0.00 | 21170646.0 | 0.0 |
| P09 | 1219.20 | 18.00 | 2014.00 | 0.00 | 0.00 | 0.00 | 44198438.4 | 0.0 |
| P10 | 1219.20 | 18.00 | 2014.00 | 0.00 | 0.00 | 0.00 | 44198438.4 | 0.0 |
| P11 | 18.00 | 363.00 | 782.00 | 0.00 | 0.00 | 0.00 | 5109588.0 | 0.0 |
| P12 | 2402.40 | 363.00 | 18.00 | 0.00 | 0.00 | 0.00 | 15697281.6 | 0.0 |
| P13 | 18.00 | 363.00 | 180.00 | 0.00 | 0.00 | 0.00 | 1176120.0 | 0.0 |
| P14 | 2402.40 | 363.00 | 18.00 | 0.00 | 0.00 | 0.00 | 15697281.6 | 0.0 |
| P15 | 2400.30 | 94.20 | 18.00 | 0.00 | 0.00 | 0.00 | 4069948.7 | 0.0 |
| P16 | 2400.30 | 18.00 | 36.00 | 0.00 | 0.00 | 0.00 | 1555394.4 | 0.0 |
| P17 | 152.40 | 18.00 | 1016.00 | 0.00 | 0.00 | 0.00 | 2787091.2 | 0.0 |
| P18 | 152.40 | 18.00 | 1016.00 | 0.00 | 0.00 | 0.00 | 2787091.2 | 0.0 |
| P19 | 18.00 | 90.00 | 1016.00 | 0.00 | 0.00 | 0.00 | 1645920.0 | 0.0 |
| P20 | 18.00 | 90.00 | 1016.00 | 0.00 | 0.00 | 0.00 | 1645920.0 | 0.0 |
| P21 | 36.00 | 39.15 | 2014.00 | 0.00 | 0.00 | 0.00 | 2838531.6 | 0.0 |
| P22 | 36.00 | 39.15 | 2014.00 | 0.00 | 0.00 | 0.00 | 2838531.6 | 0.0 |
| P23 | 36.00 | 39.15 | 2014.00 | 0.00 | 0.00 | 0.00 | 2838531.6 | 0.0 |
| P24 | 36.00 | 39.15 | 2014.00 | 0.00 | 0.00 | 0.00 | 2838531.6 | 0.0 |
| P25 | 36.00 | 39.15 | 2014.00 | 0.00 | 0.00 | 0.00 | 2838531.6 | 0.0 |
| P26 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P27 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P28 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P29 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P30 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P31 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P32 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P33 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P34 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P35 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P36 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P37 | 564.60 | 39.15 | 90.00 | 0.00 | 0.00 | 0.00 | 1989368.1 | 0.0 |
| P38 | 1183.20 | 1299.60 | 18.00 | 0.00 | 0.00 | 0.00 | 27678361.0 | 0.0 |
| P39 | 1183.20 | 1299.60 | 18.00 | 0.00 | 0.00 | 0.00 | 27678361.0 | 0.0 |
| P40 | 2402.40 | 18.00 | 406.40 | 0.00 | 0.00 | 0.00 | 17574036.5 | 0.0 |
| P41 | 2402.40 | 18.00 | 406.40 | 0.00 | 0.00 | 0.00 | 17574036.5 | 0.0 |
| P42 | 18.00 | 1299.60 | 406.40 | 0.00 | 0.00 | 0.00 | 9506833.9 | 0.0 |
| P43 | 18.00 | 1299.60 | 406.40 | 0.00 | 0.00 | 0.00 | 9506833.9 | 0.0 |
| P44 | 2438.40 | 18.00 | 54.00 | 0.00 | 0.00 | 0.00 | 2370124.8 | 0.0 |
| P45 | 2438.40 | 18.00 | 54.00 | 0.00 | 0.00 | 0.00 | 2370124.8 | 0.0 |
| P46 | 18.00 | 1335.60 | 54.00 | 0.00 | 0.00 | 0.00 | 1298203.2 | 0.0 |
| P47 | 18.00 | 1335.60 | 54.00 | 0.00 | 0.00 | 0.00 | 1298203.2 | 0.0 |
| P48 | 2438.40 | 18.00 | 54.00 | 0.00 | 0.00 | 0.00 | 2370124.8 | 0.0 |
| P49 | 2438.40 | 18.00 | 54.00 | 0.00 | 0.00 | 0.00 | 2370124.8 | 0.0 |
| P50 | 18.00 | 1335.60 | 54.00 | 0.00 | 0.00 | 0.00 | 1298203.2 | 0.0 |
| P51 | 18.00 | 1335.60 | 54.00 | 0.00 | 0.00 | 0.00 | 1298203.2 | 0.0 |
| P52 | 18.00 | 1299.60 | 90.00 | 0.00 | 0.00 | 0.00 | 2105352.0 | 0.0 |
| P53 | 18.00 | 1299.60 | 90.00 | 0.00 | 0.00 | 0.00 | 2105352.0 | 0.0 |

## Kapsam

Ölçümde başka geometrik sorun saptanmadı. Bu rapor tek gişenin ön tasarım geometrisini kapsar. Müşteri, imalat ve kullanım onayı kapsam dışındadır.
