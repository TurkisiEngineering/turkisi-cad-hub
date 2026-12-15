# STEP aktarımı · seramik-karo · r1

- Program ve alıcı — build123d 0.14.0 → build123d 0.14.0 (program kartı draft)
- Model — [seramik-karo-r1.py](seramik-karo-r1.py) → [seramik-karo-r1.step](seramik-karo-r1.step)
- Şartname — [DESIGN_SPEC.md](DESIGN_SPEC.md) §6, 2026-12-15
- Hazırlayan — step-exchange, 2026-12-15

Ders alıcısı AP214 ve AP242 kabul ediyor. Dosyanın gerçek FILE_SCHEMA değeri **AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }**. Uzunluk birimi MILLI METRE. PMI talebi yok. Düzenlenebilir parametreler Python kaynağında korunur.

İlk Python sürecinde model yeniden oluşturuldu ve ölçüldü. Ardından mm cinsinden dışa aktarıldı. İkinci süreç yalnız STEP geometrisini yükledi. Aşağıdaki farklar aktarılan değerden kaynak değerinin çıkarılmasıyla bulundu. Toleranslar [R1 ders kararlarından](girdi/04-ders/kapsam.md) alındı.

| büyüklük | kaynak | aktarılan | fark | birim | nasıl ölçüldü | aktarım toleransı |
|---|---|---|---|---|---|---|
| katı sayısı | 1 | 1 | 0 | adet | solids() | 0 |
| hacim | 234706.99999769227 | 234706.99999768622 | -6.05359673500061e-09 | mm³ | Katının B-rep hacmi | ±0.1% |
| sınır kutusu X | 0.0..150.0 | 0.0..150.0 | 0.0 / 0.0 | mm | bounding_box, iki uç | ±0.01 |
| sınır kutusu Y | 0.0..150.0 | 0.0..150.0 | 0.0 / 0.0 | mm | bounding_box, iki uç | ±0.01 |
| sınır kutusu Z | 0.0..12.0 | 0.0..12.0 | 0.0 / 0.0 | mm | bounding_box, iki uç | ±0.01 |
| D18 A kalınlığı | 7.0 | 7.0 | 0.0 | mm | Düşey doğru ve yüz kesişimleri, XY = (40, 114) | ±0.01 |
| D19 B kalınlığı | 7.0 | 7.0 | 0.0 | mm | Düşey doğru ve yüz kesişimleri, XY = (45, 35) | ±0.01 |
| D20 C kalınlığı | 7.0 | 7.0 | 0.0 | mm | Düşey doğru ve yüz kesişimleri, XY = (140, 15) | ±0.01 |
| D21 D kalınlığı | 9.0 | 9.0 | 0.0 | mm | Düşey doğru ve yüz kesişimleri, XY = (110, 100) | ±0.01 |
| D22 E kalınlığı | 11.0 | 11.0 | 0.0 | mm | Düşey doğru ve yüz kesişimleri, XY = (90, 135) | ±0.01 |
| D23 F kalınlığı | 11.0 | 11.0 | 0.0 | mm | Düşey doğru ve yüz kesişimleri, XY = (50, 75) | ±0.01 |
| D24 G kalınlığı | 12.0 | 12.0 | 0.0 | mm | Düşey doğru ve yüz kesişimleri, XY = (15, 75) | ±0.01 |
| D25 H kalınlığı | 12.0 | 12.0 | 0.0 | mm | Düşey doğru ve yüz kesişimleri, XY = (100, 40) | ±0.01 |
| D36 C bağıl kotu | 0.0 | 0.0 | 0.0 | mm | Üst yüzün A düzlemine göre yüksekliği | ±0.01 |
| D37 D bağıl kotu | 2.0 | 2.0 | 0.0 | mm | Üst yüzün A düzlemine göre yüksekliği | ±0.01 |
| D38 F bağıl kotu | 4.0 | 4.0 | 0.0 | mm | Üst yüzün A düzlemine göre yüksekliği | ±0.01 |
| D39 H bağıl kotu | 5.0 | 5.0 | 0.0 | mm | Üst yüzün A düzlemine göre yüksekliği | ±0.01 |
| K1 üst kenar | 123.84128118252409 | 123.8412811825241 | 1.4210854715202004e-14 | mm | H üst düzlemindeki eğik kenarın B-rep boyu | ±0.01 |
| K2 üst kenar | 68.62215385719104 | 68.62215385719105 | 1.4210854715202004e-14 | mm | H üst düzlemindeki eğik kenarın B-rep boyu | ±0.01 |
| D6 bant alt kenarı | 68.999 | 68.999 | 0.0 | mm | H tabanında iki köşe arasında X farkı | ±0.01 |
| D34 alt uç X | 31.001000000000005 | 31.001000000023723 | 2.3717916519672144e-11 | mm | Uzun eğik üst kenarın alt ucundaki koordinat | ±0.01 |
| D35 alt uç Y | 0.0009230769230725855 | 0.0009230768973367276 | -2.573585788923083e-11 | mm | Uzun eğik üst kenarın alt ucundaki koordinat | ±0.01 |

## Topoloji ve yön

İki ölçümde de bir geçerli katı, bir kabuk ve kenar başına iki komşu yüz saptandı. Kaynak ve geri okuma için yüz, kenar ve köşe sayıları sırasıyla [24, 65, 43] ve [24, 65, 43]. Düşey doğruların her biri Z=0 arka yüzü ile +Z yönündeki tek bir üst yüz arasında malzeme buldu. Sekiz XY konumunda aynı teraslar bulundu. Şeridin solda, üçgenin sağ altta olması eksen yönlerini de doğruluyor.

Her bölgenin sınırındaki tüm XY köşeleri iki yönde karşılaştırıldı. En büyük en yakın köşe uzaklığı 3.499819917265489e-11 mm. Alt uçtaki kısa kenar geri okumada korundu. Bütün aktarım farkları ders eşiklerinde. Bu denetim nominal Rev C geometrisinin aktarımını kapsar.

## Tekrar kontrol

Yöntem [aktarim.py](kontrol/aktarim.py) içinde. Ham ölçüler [kaynak](kontrol/kaynak.json) ve [STEP](kontrol/step.json) kayıtlarında bulunur.

STEP SHA-256 `48ac227ade489a57692f1845afb02cc15ef952f9636fdd96744e7f646c53e9a0`
