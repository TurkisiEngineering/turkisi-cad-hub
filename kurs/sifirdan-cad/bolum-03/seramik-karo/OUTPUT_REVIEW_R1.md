KARAR: APPROVED
# Bağımsız çıktı incelemesi · seramik-karo · r1

- Program — build123d 0.14.0, Python 3.12.16 (program kartı draft)
- Model — [seramik-karo-r1.py](seramik-karo-r1.py)
- Şartname — [DESIGN_SPEC.md](DESIGN_SPEC.md) r1, [ders ölçütleri](girdi/04-ders/kapsam.md)
- Tarih — 2026-12-15
- Hazırlayan — output-reviewer

[İstek](REQUEST.md), ilan, Rev C paftası, okuma notu ve ders kapsamını inceledim. WORKFLOW.json içinde reverse rotası, r1, step ve views kayıtlı. Dosya özetlerini kayıtlarla karşılaştırdım. [Doğrulama](VERIFY_R1.md) 45 ölçümün geçtiğini, [tasarım incelemesi](REVIEW_R1.md) APPROVED kararını gösteriyor. Üretim ve inceleme oturumları ayrı. Bu karar STEP ve görsellerin teslim kapsamıyla sınırlıdır.

## step

[Denetim betiğini](kontrol/cikti.py) iki ayrı süreçte sırasıyla `py` ve `step` girdileriyle çalıştırdım. Kaynağı `runpy.run_path` ile yeniden kurdum. İkinci süreçte yalnız [seramik-karo-r1.step](seramik-karo-r1.step) dosyasını `import_step` ile açtım. Dosyanın SHA-256 değeri `48ac227ade489a57692f1845afb02cc15ef952f9636fdd96744e7f646c53e9a0`.

Başlıktaki `AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }` AP214 şemasını tanımlıyor. #1726 uzunluğu mm olarak veriyor. #11–14 ile orijin (0,0,0), +Z (0,0,1), +X (1,0,0). `step_header.py` aynı şemayı, birimi ve tek MANIFOLD_SOLID_BREP kaydını okudu. `measure.py` ile ayrıca katı sayısı, hacim ve sınır kutusunu sınadım. Aşağıda yuvarlanmamış CAD değerleri yer alıyor. Fark, STEP eksi kaynak.

| Büyüklük | Kaynak | STEP | Fark | Birim | Yöntem |
|---|---:|---:|---:|---|---|
| Katı sayısı | 1 | 1 | 0 | adet | solids |
| Hacim | 234706.99999769227 | 234706.99999768622 | -6.05359673500061e-09 | mm³ | volume |
| X | 0.0..150.0 | 0.0..150.0 | 0.0 / 0.0 | mm | bounding_box |
| Y | 0.0..150.0 | 0.0..150.0 | 0.0 / 0.0 | mm | bounding_box |
| Z | 0.0..12.0 | 0.0..12.0 | 0.0 / 0.0 | mm | bounding_box |
| D6 | 68.999 | 68.999 | 0.0 | mm | H alt yatay kenar boyu |
| D34 | 31.001000000000005 | 31.001000000023723 | 2.3717916519672144e-11 | mm | K1 alt uç X |
| D35 | 0.0009230769230725855 | 0.0009230768973367276 | -2.573585788923083e-11 | mm | K1 alt uç Y |
| K1 | 123.84128118252409 | 123.8412811825241 | 1.4210854715202004e-14 | mm | Uzun eğik üst kenar boyu |
| K2 | 68.62215385719104 | 68.62215385719105 | 1.4210854715202004e-14 | mm | Kısa eğik üst kenar boyu |

Her iki modelde `is_valid`, `is_manifold` ve tek kabuğun `Closed()` sorguları doğru. 24 yüz, 65 kenar ve 43 köşe saydım. Her kenarın aynı topolojik kenarı içeren tam iki komşu yüzü var. Arka yüz Z=0 düzleminde ve alanı 22500.0 mm². X=31.0 mm şerit ile X=31.001 mm bant ucu arasındaki (31.0005, 0.0001) mm noktasında dolu Z aralığı her ikisinde 0.0..7.0 mm. H'nin kısa kenarı kaynakta 0.0009230769230769232 mm, STEP'te 0.0009230769230769 mm. D34 ve D35 için eğik kenarın parametrik uçlarını kullandım. Sekiz yüzün sıralı sınır kenarlarında başlangıç noktalarını iki yönde eşleştirdim. 78 en yakın nokta uzaklığının en büyüğü 3.499819917265489e-11 mm.

Her XY örneğinde Z yönünde bir doğru parçası ile katının kesişimi tek kesintisiz kenar verdi. İki dosyada da alt uç 0.0 mm. Pafta kotu üst uçtan A'nın üst ucunu çıkararak bulundu.

| Kontrol | XY (mm) | Kaynak kalınlığı (mm) | STEP kalınlığı (mm) | Kaynak / STEP kotu (mm) |
|---|---|---:|---:|---:|
| D18 A | (40,114) | 7.0 | 7.0 | 0.0 / 0.0 |
| D19 B | (45,35) | 7.0 | 7.0 | 0.0 / 0.0 |
| D20 C, D36 | (140,15) | 7.0 | 7.0 | 0.0 / 0.0 |
| D21 D, D37 | (110,100) | 9.0 | 9.0 | 2.0 / 2.0 |
| D22 E | (90,135) | 11.0 | 11.0 | 4.0 / 4.0 |
| D23 F, D38 | (50,75) | 11.0 | 11.0 | 4.0 / 4.0 |
| D24 G | (15,75) | 12.0 | 12.0 | 5.0 / 5.0 |
| D25 H, D39 | (100,40) | 12.0 | 12.0 | 5.0 / 5.0 |

Sonuçları [EXCHANGE_R1.md](EXCHANGE_R1.md) ile karşılaştırdım. 22 satırın tamamı uyumlu. Katı sayısı farkı 0, hacim farkı ±0.1% içinde, eksen uçları ve kontrol ölçülerinin her biri ±0.01 mm içinde. D1 ve D2'nin 150.0 mm gelmesi ölçeği, sol şerit ve sağ alt üçgenin asimetrik konumları eksen yönünü doğruluyor.

## views

[VIEWS.md](VIEWS.md) içindeki yedi PNG'yi tek tek açtım. Her dosya 2100 × 1400 piksel. Hiçbir görüntüde kırpılmış model, boş görünüş veya taşan etiket yok. Kesitleri her iki CAD katısını aynı düzlemlerle keserek denetledim. Sayılar CAD kesişimlerinden ve yüz sınırlarından okunmuştur.

| Dosya | Bakış | Kontrol ve kanıt |
|---|---|---|
| [İzometrik](views/seramik-karo-r1-izo.png) | (+X, −Y, +Z) | C üçgeni önde, G solda, E arkada. Alt ve sağ kenarlar görünür. |
| [Üst](views/seramik-karo-r1-ust.png) | −Z | X sağa, Y yukarı. Sekiz bölge Rev C planına, renkler ölçülen dört kota uyuyor. |
| [Ön](views/seramik-karo-r1-on.png) | +Y | X sağa, Z yukarı. X=100 mm sonrasında C'nin üzerinde H'nin eğik duvarı görünüyor. |
| [Sağ](views/seramik-karo-r1-sag.png) | −X | Y sağa, Z yukarı. C, H, D, E sırası ve Y=47, 84, 123 mm geçişleri doğru. |
| [X=110](views/seramik-karo-r1-kesit-x110.png) | −X | Y boyunca C, H, B, D, E sırasıyla 7, 12, 7, 9, 11 mm. STEP kesitinde geçişler Y=9.40, 72.92, 84.00, 123.00 mm. Dört kot tek profilde. |
| [Y=95](views/seramik-karo-r1-kesit-y95.png) | +Y | G, F, D kalınlıkları 12, 11, 9 mm. X geçişleri 31.00 ve 79.00 mm. |
| [Z=10](views/seramik-karo-r1-kesit-z10.png) | −Z | E, F, G birleşik tarama alanı 10263.0 mm², ayrı H alanı 4999.0 mm². A, B, C ve D kesit altında. |

Ek olarak [Türkçe raporun](seramik-karo-r1-rapor.pdf) üç A4 sayfasını Poppler ile yeniden açtım. İncelediğim görüntülerle yeniden üretilen sayfaların SHA-256 özetleri aynı. İlk sayfadaki A–H alanları, ölçtüğüm yatay STEP yüzlerinin alanlarıyla gösterilen hassasiyette eşleşiyor. İkinci sayfadaki kesit ve büyütülmüş alt uç, ölçülen profil ve 0.001 mm yerel ayrımla uyumlu. Üçüncü sayfadaki hacim, eğik kenarlar, toplamlar ve teyit listesi ölçümlerle ve ders kapsamıyla tutarlı. [Köşe](kontrol/kose.png) ve [kotlar](kontrol/kotlar.png) eklerini de açıp kontrol ettim. Bu inceleme nominal R1 çıktılarıyla sınırlıdır. Kalıp ve seri üretim onayı içermez.
