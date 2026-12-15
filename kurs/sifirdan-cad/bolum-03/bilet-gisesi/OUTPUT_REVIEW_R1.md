KARAR: APPROVED

# Bağımsız çıktı incelemesi · bilet-gisesi · r1

- **Program** SolidCraft CLI 0.59.0 ve STEP alıcısı build123d 0.14.0. İki program kartı da draft.
- **Model** `bilet-gisesi-r1.sc` · SHA-256 `3b295ce3c5c7896d3bb477b27cd8dd08a22498595a631e8c5f73e65bc8bb86c4`
- **Şartname** DESIGN_SPEC.md · r1
- **Tarih** 2026-12-15
- **Hazırlayan** output-reviewer · bağımsız oturum `[oturum kimliği yayın kopyasından çıkarıldı]`

Karar yalnızca R1 ön tasarımının STEP, çizim ve görünüş teslimlerini kapsar. Müşteri, imalat veya kullanım onayı içermez.

REQUEST.md içindeki son SolidCraft seçimini, ilan ve ders kapsamını, iki girdi PDF’sini ve beş referans görseli inceledim. WORKFLOW.json kayıtları ile dosyaların SHA-256 özetleri eşleşti. R1 doğrulaması tamamlanmış ve bağımsız tasarım incelemesi onaylanmış. Kendi ölçümümde kaynak dosyanın aynı özetli kopyasını ayrı SolidCraft sürecinde `eval --validation each_feature` ile açtım. SMLib kapalı kabuk, düz yüzler, hacim ve eksen sınırlarını verdi. Zaman çizelgesinde hata ve uyarı yok. `verify_table.py` ile yeni değerlerin D1–D199 ve V0–V5 karşılaştırmasında 205 satır geçti.

## step

`bilet-gisesi-r1.step` başlığını ve birim tanımını okudum. Şema AP242, uzunluk birimi MILLI METRE. Bir ürün içinde 53 MANIFOLD_SOLID_BREP var. Dosyayı boş bir Python sürecinde `build123d.import_step` ile yeniden açtım. Bileşik şekil ve katıların tümü geçerli. Her iki modelde de her parçada bir kabuk, altı düz yüz, 12 kenar ve sekiz köşe var.

| Özellik | SolidCraft | build123d | Birim | Aktarım sınırı |
|---|---:|---:|---|---|
| Geçerli katı / tüm katılar | 53 / 53 | 53 / 53 | adet | fark 0 |
| Katı hacimlerinin math.fsum toplamı | 463484472.1200001 | 463484472.1200001 | mm³ | ±0.1% |
| Çekirdek toplamı | 463484472.1200004 | 463484472.1200001 | mm³ | ±0.1% |
| X uçları | 0.0..2438.4 | 0.0..2438.4 | mm | ±0.01 |
| Y uçları | -76.2..1295.4 | -76.2..1295.4 | mm | ±0.01 |
| Z uçları | 0.0..2438.4 | 0.0..2438.4 | mm | ±0.01 |
| D1 · P02.xmax − P01.xmin | 2438.4 | 2438.4 | mm | ±0.01 |
| D11 · P09.ymin − P05.ymax | 838.2 | 838.2 | mm | ±0.01 |
| D13 · P18.xmin − P17.xmax | 2095.5 | 2095.5 | mm | ±0.01 |

P01–P53 için altı eksen ucuyla bire bir eşleşme buldum. 318 uç ve 159 boyda en büyük fark 0.0 mm. Banko ön ucu negatif Y, giriş solda ve üst kuşak pozitif Z yönünde. D1 ölçüsü 8 ft × 12 × 25.4 mm ile eşleşti. EXCHANGE_R1.md içindeki ölçüler, parça adları, STEP öğeleri, alıcı sırası ve iki hacim sütunu tekrar okumayla uyumlu. İki çekirdek toplamı arasındaki yaklaşık 0.0000003 mm³ fark, aynı yöntemle toplanınca ortadan kalktı.

Depodaki genel `measure.py` tek katı beklediği için çıkış kodu 1 verdi. Aynı okuma 53 katı ve geçerli bileşik bildirdi. Burada dersin bir gişe için 53 ayrı geçerli katı ve sıfır adet farkı şartını uyguladım.

## drawing

`bilet-gisesi-r1-drawing.pdf` dosyasının iki sayfasını Poppler ile görüntüledim. Pypdf ve pdfplumber ile yazıları, çizgi uçlarını, dolgu alanlarını ve sayfa sınırlarını yeniden okudum. Her iki sayfa 594 × 420 mm yatay A2. Antetlerde birinci açı simgesi ve yazısı, 1:20, mm, ahşap levha ve kayıtlar, çizen, 2026-12-15, r1, sayfa numarası ve “Türkişi CAD · Ön tasarım” var. Metinler okunaklı ve kadraj içinde. Sağ yan ön görünüşün solunda, sol giriş sağında, üst görünüş altında.

| Denetim | Yeniden ölçüm sonucu |
|---|---|
| 01 · D1–D4, D10–D17, D24, D26 | 14 ölçü. PDF’de her iki ok ucunun mesafesi × 20 ile CAD arasındaki en büyük mutlak fark 0.003528 mm. |
| 01 · A-A ve afiş | X=609.60 mm kesitindeki 15 dolgu, aynı düzlemde kesilen 15 parçanın YZ uçları ile eşleşti. Afiş çerçevesi kâğıtta 34.29 × 50.80 mm. Sağ yanda Y=266.70..952.50 ve Z=1016.00..2032.00 mm. |
| 02 · Ek ölçüler ve sayımlar | 15 uzunluk ve 11 sayım. D1–D29 için ft ve inç karşılıkları, yaklaşık değer işaretleri dahil uyumlu. |
| 02 · D41–D199 | Her P koduna üç eksen aralığı bağlı. 159 aralığın 318 ucu kaynak katılarla eşleşti. |

D1–D199 kimliklerinin her biri doğru özellikte bir kez yer alıyor. 358 sayısal değerde PDF metni ile CAD arasındaki en büyük uzunluk farkı 2.28 × 10⁻¹³ mm altında. İki antetteki ±0.10 mm boy ve koordinat ucu toleransı ile 0 adet farkı şartnameye uyuyor. DRAWING_CHECK.md tablosunda 199/199 satır AYNI. İmalat toleransı tanımlanmamış.

D36–D39 için dolu prizma hacimlerini ve eksen uçlarını kullanarak 1378 çiftin örtüşmesini, pencere ve giriş hacimlerini tekrar kontrol ettim. Sayısal artıkları ayırmak için 10⁻⁸ mm kullandım. Pozitif hacimli çakışma ve açıklıklara giren katı sayıları sıfır. 171 yüz teması tek bağlı grup oluşturuyor.

**Adet eki.** `bilet-gisesi-r1-adet.csv` ve `PARCA_LISTESI.md` içindeki 53 kod, ad, grup, üç eksendeki boy ve iki adet sütunu birbirini tutuyor. Her boyu CAD’de üst uç eksi alt uçla kontrol ettim. Pafta ve CSV toplamları tek gişe için 53, iki gişe için 106 parça.

## views

VIEWS.md listesindeki 13 PNG dosyasını tek tek açtım. Aşağıdaki adlar `views/bilet-gisesi-r1-` öneki ve `.png` uzantısıyla okunur. Model ve açıklamalar kırpılmamış. Görünüşler markasız.

| Dosya | Yön ve içerik kontrolü |
|---|---|
| on, arka | +Y ve −Y. Önde servis açıklığı ve iki dikme, arkada beş dikme, dört göz ve üç yatay sıra. |
| sag, sag-afis | −X. Banko solda, P06 kapalı, 27″ × 40″ boş afiş alanı işaretli. |
| giris, giris-perde | +X. Banko sağda, soldan giriş açık. Perde notunda 838.20 × 2014.00 mm net açıklık. |
| ust, izo | −Z ve (+X, −Y, +Z) köşesi. Üstte iki enine kayıt, izometride servis yüzü ve kapalı sağ yan. |
| kesit-x1218 | −X. X=1218 mm düzlemi 17 gövdeyi kesiyor. Raf ve orta destekler taralı. |
| kesit-y70 | +Y. Y=70 mm düzlemi 20 gövdeyi kesiyor. Raf orta bölmesi, dikme dönüşleri ve üst kayıtlar görünüyor. |
| kesit-z1524 | −Z. Z=1524 mm düzlemi 19 gövdeyi kesiyor. Giriş solda, arka sıra kesitte. |
| yonler | −Z, Z=1300 mm. Ayrı kopyada entry_right=1 ile yalnız P05 ve P06 konum değiştirdi. Her iki yönde giriş 838.20 mm. |
| sunum | Ön sol perspektif. Açık giriş, servis penceresi ve banko aynı kadrajda. |

İlk 11 görüntü 1450 × 1450 piksel, yön karşılaştırması 3400 × 1900 ve sunum 2304 × 2160 piksel. Boyut kanıtı olarak CAD ölçümlerini kullandım. Kesitlerde ilgili koordinatı alt ve üst uçları arasında bulunduran katıları saydım. Ek ölçü kararları görselinde gövde ile alınlık derinlikleri ve iki yandaki 19.05 mm bitiş payları da özgün kaynak ve ölçümlerle tutarlı.

