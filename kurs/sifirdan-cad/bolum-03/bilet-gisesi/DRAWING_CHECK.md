# Teknik resim kontrolü · bilet-gisesi · r1

- Program: SolidCraft CLI 0.59.0 (program kartı durumu: draft)
- Model: [bilet-gisesi-r1.sc](bilet-gisesi-r1.sc)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · r1
- Tarih: 2026-12-15
- Hazırlayan: drafter · Codex
- Teknik resim: [Ön tasarım paftaları](bilet-gisesi-r1-drawing.pdf)
- Model SHA-256: `3b295ce3c5c7896d3bb477b27cd8dd08a22498595a631e8c5f73e65bc8bb86c4`
- PDF SHA-256: `df3f55186c5135f4e5e150848f7fadbb76e40117e742adb415626f9ec2e2293f`

**Geri okuma** · 199 AYNI, 0 FARKLI, 0 EKSİK, 0 FAZLA. Bağımsız çıktı incelemesi sıradaki aşamadır. Bu belge müşteri, üretim veya kullanım onayı içermez.

## Kapsam ve ölçü kaynağı

Tasarım incelemesinin r1 kararı ve kayıtlı model, şartname, doğrulama ve inceleme dosyalarının özetleri denetlendi. Aynı özetteki çalışma kopyasında SolidCraft çizim komutları kullanıldı. Özgün kaynak korunmuştur.

1. **Görünüşler.** İki yatay A2 sayfası, 594 × 420 mm. İlk sayfada birinci açı düzeninde kapalı sağ yan, ön, sol giriş, arka ve önün altında üst görünüş yer alır. Ön bakış +Y, sağ −X, sol +X, arka −Y, üst −Z, izometrik göz (+X, −Y, +Z). A-A tam kesiti X=609.60 mm düzleminde, −X yönündedir. SolidCraft ölçeği altı görünüşte ve kesitte 1:20. İkinci pafta sayısal çizelgedir.
2. **Ölçü çizgileri.** SolidCraft drawing.view.base ve drawing.view.section görünüşlerinde model.edges ile seçilen köşeler drawing.dimension.add komutuyla ölçülendirildi. On dört ölçü de tam geometri sorgusundan döndü. D3, D14, D15, D16, D24 ve D26 için uçlar farklı düzlemlerde olduğundan yatay veya düşey izdüşüm bileşeni okundu. Ölçüler, şartnamenin ilgili eksen farklarıyla karşılaştırıldı. Eş düzlemdeki alternatif köşeler D2 için P04, D4 için P48 ve P49, D14 için P39, D16 için P45, D17 için P41'dir. D15, D16 ve D24 kotlarında taban altı sıfırdır. SolidCraft drawing.check bulgu vermedi.
3. **PDF.** SolidCraft drawing.scene vektörlerini, kesit dolgularını, uzatma çizgilerini, okları ve ölçü değerlerini ReportLab ile antet ve çizelgelerle birleştirdim. Üretim sonrası pypdf ve pdfplumber ile PDF'yi yeniden açtım. 419 çizgi parçasının iki ucunu SolidCraft sahnesiyle eşledim. En büyük konum farkı kâğıtta 0.000220 mm. Ölçü oklarının uçları arasındaki mesafeyi PDF'den okuyup 20 ile çarptım. Modele göre en büyük fark 0.003528 mm.
4. **İkinci ölçüm.** Aynı özetli yeni bir kopyada SolidCraft eval ile her özelliği yeniden doğruladım. Her biri tek kabuklu, kapalı, altı düz yüzlü 53 kutunun hacmi ve uçları ilk sorguyla aynı. D1-D29 şartnamedeki eksen farkları, D41-D199 her gövdenin sınır kutusundaki iki uçtur. D30-D40 parça adları, gerçek gövde sayıları, aralıklar ve geometrik kontroller üzerinden hesaplandı. inspect.interference ortak hacim bulmadı. Giriş ve pencere prizmalarıyla her kutunun üç ortak boyu denetlendi. İki pozitif ortak boy ve üçüncü eksende sıfır açıklık veren yüz temaslarından tek bağlı grup çıktı. Kayan nokta artıklarını ayırma eşiği 1e-8 mm.
5. **Birimler ve toleranslar.** [Ders kararları](girdi/04-ders/kapsam.md) uyarınca uzunluk ve konumlarda ±0.10 mm her uç için ayrı uygulanır. Adet farkı 0 olmalıdır. İmalat toleransı belirtilmemiştir. İki antette de aynı ölçüt ve birinci açı simgesi bulunur. D1-D29 karşılıklarında 1 ft = 12 inç, 1 inç = 25.4 mm kullanıldı. Tam çeyrek inç katı olmayan karşılıklar ≈ ile gösterildi. Metinden okunan değer eksi güncel model ölçümü, tabloda iki basamakla yazıldı. En büyük mutlak fark 2.27e-13 mm. Her D kimliği yalnız bir kez bulundu.
6. **Ek işaretler.** Kapalı sağ yandaki afiş alanı 27″ × 40″, boş ve işaretsizdir. PDF çizgi merkezlerinden okunan dikdörtgen 34.29 × 50.80 mm. Ölçekle geri çevrilen sınırlar Y=266.70..952.50 ve Z=1016.00..2032.00 mm. Sol görünüşte perde notu, üst görünüşte giriş oku bulunur. Bu işaretler parça sayımına girmez. İkinci paftada P01-P53 için tek gişe toplamı 53 ve iki gişe toplamı 106 adet okundu.
7. **Görsel kontrol.** Her iki sayfayı Poppler ile PNG'ye açtım. Pencere ölçü etiketi panel ek çizgisinden uzaklaştırıldı. Son görüntülerde antet, ölçüler, tablo satırları ve kesit işaretleri kırpılmadan okunuyor.

## Ölçü karşılaştırması

| id | özellik | resimde | model ölçülen | fark | birim | görünüş | sonuç |
|---|---|---|---|---|---|---|---|
| D1 | Gövde genişliği | 2438.40 ±0.10 | 2438.40 | 0.00 | mm | 01 · ön | AYNI |
| D2 | Gövde derinliği | 1219.20 ±0.10 | 1219.20 | 0.00 | mm | 01 · kapalı sağ | AYNI |
| D3 | Toplam yükseklik | 2438.40 ±0.10 | 2438.40 | 0.00 | mm | 01 · ön | AYNI |
| D4 | Alınlık dış derinliği | 1371.60 ±0.10 | 1371.60 | 0.00 | mm | 01 · kapalı sağ | AYNI |
| D5 | Alınlık ön taşma | 76.20 ±0.10 | 76.20 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D6 | Alınlık arka taşma | 76.20 ±0.10 | 76.20 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D7 | Banko ön çıkma | 76.20 ±0.10 | 76.20 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D8 | Arka kaplama ve kayıt | 57.15 ±0.10 | 57.15 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D9 | Taban derinliği | 1276.35 ±0.10 | 1276.35 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D10 | Giriş ön dolu kesim | 381.00 ±0.10 | 381.00 | 0.00 | mm | 01 · sol giriş | AYNI |
| D11 | Giriş net genişliği | 838.20 ±0.10 | 838.20 | 0.00 | mm | 01 · sol giriş | AYNI |
| D12 | Giriş net yüksekliği | 2014.00 ±0.10 | 2014.00 | 0.00 | mm | 01 · sol giriş | AYNI |
| D13 | Pencere net genişliği | 2095.50 ±0.10 | 2095.50 | 0.00 | mm | 01 · ön | AYNI |
| D14 | Pencere net yüksekliği | 1016.00 ±0.10 | 1016.00 | 0.00 | mm | 01 · ön | AYNI |
| D15 | Banko üst kotu | 1016.00 ±0.10 | 1016.00 | 0.00 | mm | 01 · ön | AYNI |
| D16 | Alınlık alt kotu | 2032.00 ±0.10 | 2032.00 | 0.00 | mm | 01 · arka | AYNI |
| D17 | Alınlık yüksekliği | 406.40 ±0.10 | 406.40 | 0.00 | mm | 01 · kapalı sağ | AYNI |
| D18 | Ön sol bitiş | 19.05 ±0.10 | 19.05 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D19 | Ön sağ bitiş | 19.05 ±0.10 | 19.05 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D20 | Ön sol dikme | 152.40 ±0.10 | 152.40 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D21 | Ön sağ dikme | 152.40 ±0.10 | 152.40 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D22 | Taban kalınlığı | 18.00 ±0.10 | 18.00 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D23 | Raf derinliği | 363.00 ±0.10 | 363.00 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D24 | Raf üst kotu | 818.00 ±0.10 | 818.00 | 0.00 | mm | 01 · kesit A-A | AYNI |
| D25 | Raf net yüksekliği | 180.00 ±0.10 | 180.00 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D26 | Banko toplam derinliği | 457.20 ±0.10 | 457.20 | 0.00 | mm | 01 · kesit A-A | AYNI |
| D27 | Arka kayıttan alınlık dışına pay | 19.05 ±0.10 | 19.05 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D28 | İç tabla sol genişleme | 1.05 ±0.10 | 1.05 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D29 | İç tabla sağ genişleme | 1.05 ±0.10 | 1.05 | 0.00 | mm | 02 · ek ölçü | AYNI |
| D30 | Arka dikme sayısı | 5 | 5 | 0 | adet | 02 · sayım | AYNI |
| D31 | Arka göz sayısı | 4 | 4 | 0 | adet | 02 · sayım | AYNI |
| D32 | Yatay arka kayıt sayısı | 12 | 12 | 0 | adet | 02 · sayım | AYNI |
| D33 | Çevre kuşağı parça sayısı | 8 | 8 | 0 | adet | 02 · sayım | AYNI |
| D34 | Enine üst kayıt sayısı | 2 | 2 | 0 | adet | 02 · sayım | AYNI |
| D35 | Geçerli katı sayısı | 53 | 53 | 0 | adet | 02 · sayım | AYNI |
| D36 | Pozitif hacimde kesişen çiftler | 0 | 0 | 0 | adet | 02 · sayım | AYNI |
| D37 | Girişe giren parça sayısı | 0 | 0 | 0 | adet | 02 · sayım | AYNI |
| D38 | Pencereye giren parça sayısı | 0 | 0 | 0 | adet | 02 · sayım | AYNI |
| D39 | Yüz temasıyla bağlı parça grubu | 1 | 1 | 0 | adet | 02 · sayım | AYNI |
| D40 | Ön dikme sayısı | 2 | 2 | 0 | adet | 02 · sayım | AYNI |
| D41 | P01 · Taban sol · X | 0.00..1219.20 ±0.10 | 0.00..1219.20 | 0.00..0.00 | mm | 02 · P01 · Taban sol · X | AYNI |
| D42 | P01 · Taban sol · Y | 0.00..1276.35 ±0.10 | 0.00..1276.35 | 0.00..0.00 | mm | 02 · P01 · Taban sol · Y | AYNI |
| D43 | P01 · Taban sol · Z | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P01 · Taban sol · Z | AYNI |
| D44 | P02 · Taban sağ · X | 1219.20..2438.40 ±0.10 | 1219.20..2438.40 | 0.00..0.00 | mm | 02 · P02 · Taban sağ · X | AYNI |
| D45 | P02 · Taban sağ · Y | 0.00..1276.35 ±0.10 | 0.00..1276.35 | 0.00..0.00 | mm | 02 · P02 · Taban sağ · Y | AYNI |
| D46 | P02 · Taban sağ · Z | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P02 · Taban sağ · Z | AYNI |
| D47 | P03 · Ön bitiş sol · X | 0.00..19.05 ±0.10 | 0.00..19.05 | 0.00..0.00 | mm | 02 · P03 · Ön bitiş sol · X | AYNI |
| D48 | P03 · Ön bitiş sol · Y | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P03 · Ön bitiş sol · Y | AYNI |
| D49 | P03 · Ön bitiş sol · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P03 · Ön bitiş sol · Z | AYNI |
| D50 | P04 · Ön bitiş sağ · X | 2419.35..2438.40 ±0.10 | 2419.35..2438.40 | 0.00..0.00 | mm | 02 · P04 · Ön bitiş sağ · X | AYNI |
| D51 | P04 · Ön bitiş sağ · Y | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P04 · Ön bitiş sağ · Y | AYNI |
| D52 | P04 · Ön bitiş sağ · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P04 · Ön bitiş sağ · Z | AYNI |
| D53 | P05 · Giriş yanı · X | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P05 · Giriş yanı · X | AYNI |
| D54 | P05 · Giriş yanı · Y | 18.00..381.00 ±0.10 | 18.00..381.00 | 0.00..0.00 | mm | 02 · P05 · Giriş yanı · Y | AYNI |
| D55 | P05 · Giriş yanı · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P05 · Giriş yanı · Z | AYNI |
| D56 | P06 · Kapalı yan · X | 2420.40..2438.40 ±0.10 | 2420.40..2438.40 | 0.00..0.00 | mm | 02 · P06 · Kapalı yan · X | AYNI |
| D57 | P06 · Kapalı yan · Y | 18.00..1219.20 ±0.10 | 18.00..1219.20 | 0.00..0.00 | mm | 02 · P06 · Kapalı yan · Y | AYNI |
| D58 | P06 · Kapalı yan · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P06 · Kapalı yan · Z | AYNI |
| D59 | P07 · Ön panel sol · X | 19.05..1219.20 ±0.10 | 19.05..1219.20 | 0.00..0.00 | mm | 02 · P07 · Ön panel sol · X | AYNI |
| D60 | P07 · Ön panel sol · Y | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P07 · Ön panel sol · Y | AYNI |
| D61 | P07 · Ön panel sol · Z | 18.00..998.00 ±0.10 | 18.00..998.00 | 0.00..0.00 | mm | 02 · P07 · Ön panel sol · Z | AYNI |
| D62 | P08 · Ön panel sağ · X | 1219.20..2419.35 ±0.10 | 1219.20..2419.35 | 0.00..0.00 | mm | 02 · P08 · Ön panel sağ · X | AYNI |
| D63 | P08 · Ön panel sağ · Y | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P08 · Ön panel sağ · Y | AYNI |
| D64 | P08 · Ön panel sağ · Z | 18.00..998.00 ±0.10 | 18.00..998.00 | 0.00..0.00 | mm | 02 · P08 · Ön panel sağ · Z | AYNI |
| D65 | P09 · Arka panel sol · X | 0.00..1219.20 ±0.10 | 0.00..1219.20 | 0.00..0.00 | mm | 02 · P09 · Arka panel sol · X | AYNI |
| D66 | P09 · Arka panel sol · Y | 1219.20..1237.20 ±0.10 | 1219.20..1237.20 | 0.00..0.00 | mm | 02 · P09 · Arka panel sol · Y | AYNI |
| D67 | P09 · Arka panel sol · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P09 · Arka panel sol · Z | AYNI |
| D68 | P10 · Arka panel sağ · X | 1219.20..2438.40 ±0.10 | 1219.20..2438.40 | 0.00..0.00 | mm | 02 · P10 · Arka panel sağ · X | AYNI |
| D69 | P10 · Arka panel sağ · Y | 1219.20..1237.20 ±0.10 | 1219.20..1237.20 | 0.00..0.00 | mm | 02 · P10 · Arka panel sağ · Y | AYNI |
| D70 | P10 · Arka panel sağ · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P10 · Arka panel sağ · Z | AYNI |
| D71 | P11 · Raf altı orta destek · X | 1210.20..1228.20 ±0.10 | 1210.20..1228.20 | 0.00..0.00 | mm | 02 · P11 · Raf altı orta destek · X | AYNI |
| D72 | P11 · Raf altı orta destek · Y | 18.00..381.00 ±0.10 | 18.00..381.00 | 0.00..0.00 | mm | 02 · P11 · Raf altı orta destek · Y | AYNI |
| D73 | P11 · Raf altı orta destek · Z | 18.00..800.00 ±0.10 | 18.00..800.00 | 0.00..0.00 | mm | 02 · P11 · Raf altı orta destek · Z | AYNI |
| D74 | P12 · Alt raf · X | 18.00..2420.40 ±0.10 | 18.00..2420.40 | 0.00..0.00 | mm | 02 · P12 · Alt raf · X | AYNI |
| D75 | P12 · Alt raf · Y | 18.00..381.00 ±0.10 | 18.00..381.00 | 0.00..0.00 | mm | 02 · P12 · Alt raf · Y | AYNI |
| D76 | P12 · Alt raf · Z | 800.00..818.00 ±0.10 | 800.00..818.00 | 0.00..0.00 | mm | 02 · P12 · Alt raf · Z | AYNI |
| D77 | P13 · Raf üstü orta destek · X | 1210.20..1228.20 ±0.10 | 1210.20..1228.20 | 0.00..0.00 | mm | 02 · P13 · Raf üstü orta destek · X | AYNI |
| D78 | P13 · Raf üstü orta destek · Y | 18.00..381.00 ±0.10 | 18.00..381.00 | 0.00..0.00 | mm | 02 · P13 · Raf üstü orta destek · Y | AYNI |
| D79 | P13 · Raf üstü orta destek · Z | 818.00..998.00 ±0.10 | 818.00..998.00 | 0.00..0.00 | mm | 02 · P13 · Raf üstü orta destek · Z | AYNI |
| D80 | P14 · Banko iç tabla · X | 18.00..2420.40 ±0.10 | 18.00..2420.40 | 0.00..0.00 | mm | 02 · P14 · Banko iç tabla · X | AYNI |
| D81 | P14 · Banko iç tabla · Y | 18.00..381.00 ±0.10 | 18.00..381.00 | 0.00..0.00 | mm | 02 · P14 · Banko iç tabla · Y | AYNI |
| D82 | P14 · Banko iç tabla · Z | 998.00..1016.00 ±0.10 | 998.00..1016.00 | 0.00..0.00 | mm | 02 · P14 · Banko iç tabla · Z | AYNI |
| D83 | P15 · Banko ön tabla · X | 19.05..2419.35 ±0.10 | 19.05..2419.35 | 0.00..0.00 | mm | 02 · P15 · Banko ön tabla · X | AYNI |
| D84 | P15 · Banko ön tabla · Y | -76.20..18.00 ±0.10 | -76.20..18.00 | 0.00..0.00 | mm | 02 · P15 · Banko ön tabla · Y | AYNI |
| D85 | P15 · Banko ön tabla · Z | 998.00..1016.00 ±0.10 | 998.00..1016.00 | 0.00..0.00 | mm | 02 · P15 · Banko ön tabla · Z | AYNI |
| D86 | P16 · Banko ön kayıt · X | 19.05..2419.35 ±0.10 | 19.05..2419.35 | 0.00..0.00 | mm | 02 · P16 · Banko ön kayıt · X | AYNI |
| D87 | P16 · Banko ön kayıt · Y | -76.20..-58.20 ±0.10 | -76.20..-58.20 | 0.00..0.00 | mm | 02 · P16 · Banko ön kayıt · Y | AYNI |
| D88 | P16 · Banko ön kayıt · Z | 962.00..998.00 ±0.10 | 962.00..998.00 | 0.00..0.00 | mm | 02 · P16 · Banko ön kayıt · Z | AYNI |
| D89 | P17 · Ön dikme sol · X | 19.05..171.45 ±0.10 | 19.05..171.45 | 0.00..0.00 | mm | 02 · P17 · Ön dikme sol · X | AYNI |
| D90 | P17 · Ön dikme sol · Y | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P17 · Ön dikme sol · Y | AYNI |
| D91 | P17 · Ön dikme sol · Z | 1016.00..2032.00 ±0.10 | 1016.00..2032.00 | 0.00..0.00 | mm | 02 · P17 · Ön dikme sol · Z | AYNI |
| D92 | P18 · Ön dikme sağ · X | 2266.95..2419.35 ±0.10 | 2266.95..2419.35 | 0.00..0.00 | mm | 02 · P18 · Ön dikme sağ · X | AYNI |
| D93 | P18 · Ön dikme sağ · Y | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P18 · Ön dikme sağ · Y | AYNI |
| D94 | P18 · Ön dikme sağ · Z | 1016.00..2032.00 ±0.10 | 1016.00..2032.00 | 0.00..0.00 | mm | 02 · P18 · Ön dikme sağ · Z | AYNI |
| D95 | P19 · Dikme dönüşü sol · X | 153.45..171.45 ±0.10 | 153.45..171.45 | 0.00..0.00 | mm | 02 · P19 · Dikme dönüşü sol · X | AYNI |
| D96 | P19 · Dikme dönüşü sol · Y | 18.00..108.00 ±0.10 | 18.00..108.00 | 0.00..0.00 | mm | 02 · P19 · Dikme dönüşü sol · Y | AYNI |
| D97 | P19 · Dikme dönüşü sol · Z | 1016.00..2032.00 ±0.10 | 1016.00..2032.00 | 0.00..0.00 | mm | 02 · P19 · Dikme dönüşü sol · Z | AYNI |
| D98 | P20 · Dikme dönüşü sağ · X | 2266.95..2284.95 ±0.10 | 2266.95..2284.95 | 0.00..0.00 | mm | 02 · P20 · Dikme dönüşü sağ · X | AYNI |
| D99 | P20 · Dikme dönüşü sağ · Y | 18.00..108.00 ±0.10 | 18.00..108.00 | 0.00..0.00 | mm | 02 · P20 · Dikme dönüşü sağ · Y | AYNI |
| D100 | P20 · Dikme dönüşü sağ · Z | 1016.00..2032.00 ±0.10 | 1016.00..2032.00 | 0.00..0.00 | mm | 02 · P20 · Dikme dönüşü sağ · Z | AYNI |
| D101 | P21 · Arka dikme 1 · X | 0.00..36.00 ±0.10 | 0.00..36.00 | 0.00..0.00 | mm | 02 · P21 · Arka dikme 1 · X | AYNI |
| D102 | P21 · Arka dikme 1 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P21 · Arka dikme 1 · Y | AYNI |
| D103 | P21 · Arka dikme 1 · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P21 · Arka dikme 1 · Z | AYNI |
| D104 | P22 · Arka dikme 2 · X | 600.60..636.60 ±0.10 | 600.60..636.60 | 0.00..0.00 | mm | 02 · P22 · Arka dikme 2 · X | AYNI |
| D105 | P22 · Arka dikme 2 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P22 · Arka dikme 2 · Y | AYNI |
| D106 | P22 · Arka dikme 2 · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P22 · Arka dikme 2 · Z | AYNI |
| D107 | P23 · Arka dikme 3 · X | 1201.20..1237.20 ±0.10 | 1201.20..1237.20 | 0.00..0.00 | mm | 02 · P23 · Arka dikme 3 · X | AYNI |
| D108 | P23 · Arka dikme 3 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P23 · Arka dikme 3 · Y | AYNI |
| D109 | P23 · Arka dikme 3 · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P23 · Arka dikme 3 · Z | AYNI |
| D110 | P24 · Arka dikme 4 · X | 1801.80..1837.80 ±0.10 | 1801.80..1837.80 | 0.00..0.00 | mm | 02 · P24 · Arka dikme 4 · X | AYNI |
| D111 | P24 · Arka dikme 4 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P24 · Arka dikme 4 · Y | AYNI |
| D112 | P24 · Arka dikme 4 · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P24 · Arka dikme 4 · Z | AYNI |
| D113 | P25 · Arka dikme 5 · X | 2402.40..2438.40 ±0.10 | 2402.40..2438.40 | 0.00..0.00 | mm | 02 · P25 · Arka dikme 5 · X | AYNI |
| D114 | P25 · Arka dikme 5 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P25 · Arka dikme 5 · Y | AYNI |
| D115 | P25 · Arka dikme 5 · Z | 18.00..2032.00 ±0.10 | 18.00..2032.00 | 0.00..0.00 | mm | 02 · P25 · Arka dikme 5 · Z | AYNI |
| D116 | P26 · Arka alt kayıt 1 · X | 36.00..600.60 ±0.10 | 36.00..600.60 | 0.00..0.00 | mm | 02 · P26 · Arka alt kayıt 1 · X | AYNI |
| D117 | P26 · Arka alt kayıt 1 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P26 · Arka alt kayıt 1 · Y | AYNI |
| D118 | P26 · Arka alt kayıt 1 · Z | 18.00..108.00 ±0.10 | 18.00..108.00 | 0.00..0.00 | mm | 02 · P26 · Arka alt kayıt 1 · Z | AYNI |
| D119 | P27 · Arka alt kayıt 2 · X | 636.60..1201.20 ±0.10 | 636.60..1201.20 | 0.00..0.00 | mm | 02 · P27 · Arka alt kayıt 2 · X | AYNI |
| D120 | P27 · Arka alt kayıt 2 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P27 · Arka alt kayıt 2 · Y | AYNI |
| D121 | P27 · Arka alt kayıt 2 · Z | 18.00..108.00 ±0.10 | 18.00..108.00 | 0.00..0.00 | mm | 02 · P27 · Arka alt kayıt 2 · Z | AYNI |
| D122 | P28 · Arka alt kayıt 3 · X | 1237.20..1801.80 ±0.10 | 1237.20..1801.80 | 0.00..0.00 | mm | 02 · P28 · Arka alt kayıt 3 · X | AYNI |
| D123 | P28 · Arka alt kayıt 3 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P28 · Arka alt kayıt 3 · Y | AYNI |
| D124 | P28 · Arka alt kayıt 3 · Z | 18.00..108.00 ±0.10 | 18.00..108.00 | 0.00..0.00 | mm | 02 · P28 · Arka alt kayıt 3 · Z | AYNI |
| D125 | P29 · Arka alt kayıt 4 · X | 1837.80..2402.40 ±0.10 | 1837.80..2402.40 | 0.00..0.00 | mm | 02 · P29 · Arka alt kayıt 4 · X | AYNI |
| D126 | P29 · Arka alt kayıt 4 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P29 · Arka alt kayıt 4 · Y | AYNI |
| D127 | P29 · Arka alt kayıt 4 · Z | 18.00..108.00 ±0.10 | 18.00..108.00 | 0.00..0.00 | mm | 02 · P29 · Arka alt kayıt 4 · Z | AYNI |
| D128 | P30 · Arka orta kayıt 1 · X | 36.00..600.60 ±0.10 | 36.00..600.60 | 0.00..0.00 | mm | 02 · P30 · Arka orta kayıt 1 · X | AYNI |
| D129 | P30 · Arka orta kayıt 1 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P30 · Arka orta kayıt 1 · Y | AYNI |
| D130 | P30 · Arka orta kayıt 1 · Z | 717.00..807.00 ±0.10 | 717.00..807.00 | 0.00..0.00 | mm | 02 · P30 · Arka orta kayıt 1 · Z | AYNI |
| D131 | P31 · Arka orta kayıt 2 · X | 636.60..1201.20 ±0.10 | 636.60..1201.20 | 0.00..0.00 | mm | 02 · P31 · Arka orta kayıt 2 · X | AYNI |
| D132 | P31 · Arka orta kayıt 2 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P31 · Arka orta kayıt 2 · Y | AYNI |
| D133 | P31 · Arka orta kayıt 2 · Z | 717.00..807.00 ±0.10 | 717.00..807.00 | 0.00..0.00 | mm | 02 · P31 · Arka orta kayıt 2 · Z | AYNI |
| D134 | P32 · Arka orta kayıt 3 · X | 1237.20..1801.80 ±0.10 | 1237.20..1801.80 | 0.00..0.00 | mm | 02 · P32 · Arka orta kayıt 3 · X | AYNI |
| D135 | P32 · Arka orta kayıt 3 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P32 · Arka orta kayıt 3 · Y | AYNI |
| D136 | P32 · Arka orta kayıt 3 · Z | 717.00..807.00 ±0.10 | 717.00..807.00 | 0.00..0.00 | mm | 02 · P32 · Arka orta kayıt 3 · Z | AYNI |
| D137 | P33 · Arka orta kayıt 4 · X | 1837.80..2402.40 ±0.10 | 1837.80..2402.40 | 0.00..0.00 | mm | 02 · P33 · Arka orta kayıt 4 · X | AYNI |
| D138 | P33 · Arka orta kayıt 4 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P33 · Arka orta kayıt 4 · Y | AYNI |
| D139 | P33 · Arka orta kayıt 4 · Z | 717.00..807.00 ±0.10 | 717.00..807.00 | 0.00..0.00 | mm | 02 · P33 · Arka orta kayıt 4 · Z | AYNI |
| D140 | P34 · Arka üst kayıt 1 · X | 36.00..600.60 ±0.10 | 36.00..600.60 | 0.00..0.00 | mm | 02 · P34 · Arka üst kayıt 1 · X | AYNI |
| D141 | P34 · Arka üst kayıt 1 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P34 · Arka üst kayıt 1 · Y | AYNI |
| D142 | P34 · Arka üst kayıt 1 · Z | 1479.00..1569.00 ±0.10 | 1479.00..1569.00 | 0.00..0.00 | mm | 02 · P34 · Arka üst kayıt 1 · Z | AYNI |
| D143 | P35 · Arka üst kayıt 2 · X | 636.60..1201.20 ±0.10 | 636.60..1201.20 | 0.00..0.00 | mm | 02 · P35 · Arka üst kayıt 2 · X | AYNI |
| D144 | P35 · Arka üst kayıt 2 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P35 · Arka üst kayıt 2 · Y | AYNI |
| D145 | P35 · Arka üst kayıt 2 · Z | 1479.00..1569.00 ±0.10 | 1479.00..1569.00 | 0.00..0.00 | mm | 02 · P35 · Arka üst kayıt 2 · Z | AYNI |
| D146 | P36 · Arka üst kayıt 3 · X | 1237.20..1801.80 ±0.10 | 1237.20..1801.80 | 0.00..0.00 | mm | 02 · P36 · Arka üst kayıt 3 · X | AYNI |
| D147 | P36 · Arka üst kayıt 3 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P36 · Arka üst kayıt 3 · Y | AYNI |
| D148 | P36 · Arka üst kayıt 3 · Z | 1479.00..1569.00 ±0.10 | 1479.00..1569.00 | 0.00..0.00 | mm | 02 · P36 · Arka üst kayıt 3 · Z | AYNI |
| D149 | P37 · Arka üst kayıt 4 · X | 1837.80..2402.40 ±0.10 | 1837.80..2402.40 | 0.00..0.00 | mm | 02 · P37 · Arka üst kayıt 4 · X | AYNI |
| D150 | P37 · Arka üst kayıt 4 · Y | 1237.20..1276.35 ±0.10 | 1237.20..1276.35 | 0.00..0.00 | mm | 02 · P37 · Arka üst kayıt 4 · Y | AYNI |
| D151 | P37 · Arka üst kayıt 4 · Z | 1479.00..1569.00 ±0.10 | 1479.00..1569.00 | 0.00..0.00 | mm | 02 · P37 · Arka üst kayıt 4 · Z | AYNI |
| D152 | P38 · Tavan sol · X | 36.00..1219.20 ±0.10 | 36.00..1219.20 | 0.00..0.00 | mm | 02 · P38 · Tavan sol · X | AYNI |
| D153 | P38 · Tavan sol · Y | -40.20..1259.40 ±0.10 | -40.20..1259.40 | 0.00..0.00 | mm | 02 · P38 · Tavan sol · Y | AYNI |
| D154 | P38 · Tavan sol · Z | 2032.00..2050.00 ±0.10 | 2032.00..2050.00 | 0.00..0.00 | mm | 02 · P38 · Tavan sol · Z | AYNI |
| D155 | P39 · Tavan sağ · X | 1219.20..2402.40 ±0.10 | 1219.20..2402.40 | 0.00..0.00 | mm | 02 · P39 · Tavan sağ · X | AYNI |
| D156 | P39 · Tavan sağ · Y | -40.20..1259.40 ±0.10 | -40.20..1259.40 | 0.00..0.00 | mm | 02 · P39 · Tavan sağ · Y | AYNI |
| D157 | P39 · Tavan sağ · Z | 2032.00..2050.00 ±0.10 | 2032.00..2050.00 | 0.00..0.00 | mm | 02 · P39 · Tavan sağ · Z | AYNI |
| D158 | P40 · Alınlık ön · X | 18.00..2420.40 ±0.10 | 18.00..2420.40 | 0.00..0.00 | mm | 02 · P40 · Alınlık ön · X | AYNI |
| D159 | P40 · Alınlık ön · Y | -58.20..-40.20 ±0.10 | -58.20..-40.20 | 0.00..0.00 | mm | 02 · P40 · Alınlık ön · Y | AYNI |
| D160 | P40 · Alınlık ön · Z | 2032.00..2438.40 ±0.10 | 2032.00..2438.40 | 0.00..0.00 | mm | 02 · P40 · Alınlık ön · Z | AYNI |
| D161 | P41 · Alınlık arka · X | 18.00..2420.40 ±0.10 | 18.00..2420.40 | 0.00..0.00 | mm | 02 · P41 · Alınlık arka · X | AYNI |
| D162 | P41 · Alınlık arka · Y | 1259.40..1277.40 ±0.10 | 1259.40..1277.40 | 0.00..0.00 | mm | 02 · P41 · Alınlık arka · Y | AYNI |
| D163 | P41 · Alınlık arka · Z | 2032.00..2438.40 ±0.10 | 2032.00..2438.40 | 0.00..0.00 | mm | 02 · P41 · Alınlık arka · Z | AYNI |
| D164 | P42 · Alınlık sol · X | 18.00..36.00 ±0.10 | 18.00..36.00 | 0.00..0.00 | mm | 02 · P42 · Alınlık sol · X | AYNI |
| D165 | P42 · Alınlık sol · Y | -40.20..1259.40 ±0.10 | -40.20..1259.40 | 0.00..0.00 | mm | 02 · P42 · Alınlık sol · Y | AYNI |
| D166 | P42 · Alınlık sol · Z | 2032.00..2438.40 ±0.10 | 2032.00..2438.40 | 0.00..0.00 | mm | 02 · P42 · Alınlık sol · Z | AYNI |
| D167 | P43 · Alınlık sağ · X | 2402.40..2420.40 ±0.10 | 2402.40..2420.40 | 0.00..0.00 | mm | 02 · P43 · Alınlık sağ · X | AYNI |
| D168 | P43 · Alınlık sağ · Y | -40.20..1259.40 ±0.10 | -40.20..1259.40 | 0.00..0.00 | mm | 02 · P43 · Alınlık sağ · Y | AYNI |
| D169 | P43 · Alınlık sağ · Z | 2032.00..2438.40 ±0.10 | 2032.00..2438.40 | 0.00..0.00 | mm | 02 · P43 · Alınlık sağ · Z | AYNI |
| D170 | P44 · Alt kuşak ön · X | 0.00..2438.40 ±0.10 | 0.00..2438.40 | 0.00..0.00 | mm | 02 · P44 · Alt kuşak ön · X | AYNI |
| D171 | P44 · Alt kuşak ön · Y | -76.20..-58.20 ±0.10 | -76.20..-58.20 | 0.00..0.00 | mm | 02 · P44 · Alt kuşak ön · Y | AYNI |
| D172 | P44 · Alt kuşak ön · Z | 2032.00..2086.00 ±0.10 | 2032.00..2086.00 | 0.00..0.00 | mm | 02 · P44 · Alt kuşak ön · Z | AYNI |
| D173 | P45 · Alt kuşak arka · X | 0.00..2438.40 ±0.10 | 0.00..2438.40 | 0.00..0.00 | mm | 02 · P45 · Alt kuşak arka · X | AYNI |
| D174 | P45 · Alt kuşak arka · Y | 1277.40..1295.40 ±0.10 | 1277.40..1295.40 | 0.00..0.00 | mm | 02 · P45 · Alt kuşak arka · Y | AYNI |
| D175 | P45 · Alt kuşak arka · Z | 2032.00..2086.00 ±0.10 | 2032.00..2086.00 | 0.00..0.00 | mm | 02 · P45 · Alt kuşak arka · Z | AYNI |
| D176 | P46 · Alt kuşak sol · X | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P46 · Alt kuşak sol · X | AYNI |
| D177 | P46 · Alt kuşak sol · Y | -58.20..1277.40 ±0.10 | -58.20..1277.40 | 0.00..0.00 | mm | 02 · P46 · Alt kuşak sol · Y | AYNI |
| D178 | P46 · Alt kuşak sol · Z | 2032.00..2086.00 ±0.10 | 2032.00..2086.00 | 0.00..0.00 | mm | 02 · P46 · Alt kuşak sol · Z | AYNI |
| D179 | P47 · Alt kuşak sağ · X | 2420.40..2438.40 ±0.10 | 2420.40..2438.40 | 0.00..0.00 | mm | 02 · P47 · Alt kuşak sağ · X | AYNI |
| D180 | P47 · Alt kuşak sağ · Y | -58.20..1277.40 ±0.10 | -58.20..1277.40 | 0.00..0.00 | mm | 02 · P47 · Alt kuşak sağ · Y | AYNI |
| D181 | P47 · Alt kuşak sağ · Z | 2032.00..2086.00 ±0.10 | 2032.00..2086.00 | 0.00..0.00 | mm | 02 · P47 · Alt kuşak sağ · Z | AYNI |
| D182 | P48 · Üst kuşak ön · X | 0.00..2438.40 ±0.10 | 0.00..2438.40 | 0.00..0.00 | mm | 02 · P48 · Üst kuşak ön · X | AYNI |
| D183 | P48 · Üst kuşak ön · Y | -76.20..-58.20 ±0.10 | -76.20..-58.20 | 0.00..0.00 | mm | 02 · P48 · Üst kuşak ön · Y | AYNI |
| D184 | P48 · Üst kuşak ön · Z | 2384.40..2438.40 ±0.10 | 2384.40..2438.40 | 0.00..0.00 | mm | 02 · P48 · Üst kuşak ön · Z | AYNI |
| D185 | P49 · Üst kuşak arka · X | 0.00..2438.40 ±0.10 | 0.00..2438.40 | 0.00..0.00 | mm | 02 · P49 · Üst kuşak arka · X | AYNI |
| D186 | P49 · Üst kuşak arka · Y | 1277.40..1295.40 ±0.10 | 1277.40..1295.40 | 0.00..0.00 | mm | 02 · P49 · Üst kuşak arka · Y | AYNI |
| D187 | P49 · Üst kuşak arka · Z | 2384.40..2438.40 ±0.10 | 2384.40..2438.40 | 0.00..0.00 | mm | 02 · P49 · Üst kuşak arka · Z | AYNI |
| D188 | P50 · Üst kuşak sol · X | 0.00..18.00 ±0.10 | 0.00..18.00 | 0.00..0.00 | mm | 02 · P50 · Üst kuşak sol · X | AYNI |
| D189 | P50 · Üst kuşak sol · Y | -58.20..1277.40 ±0.10 | -58.20..1277.40 | 0.00..0.00 | mm | 02 · P50 · Üst kuşak sol · Y | AYNI |
| D190 | P50 · Üst kuşak sol · Z | 2384.40..2438.40 ±0.10 | 2384.40..2438.40 | 0.00..0.00 | mm | 02 · P50 · Üst kuşak sol · Z | AYNI |
| D191 | P51 · Üst kuşak sağ · X | 2420.40..2438.40 ±0.10 | 2420.40..2438.40 | 0.00..0.00 | mm | 02 · P51 · Üst kuşak sağ · X | AYNI |
| D192 | P51 · Üst kuşak sağ · Y | -58.20..1277.40 ±0.10 | -58.20..1277.40 | 0.00..0.00 | mm | 02 · P51 · Üst kuşak sağ · Y | AYNI |
| D193 | P51 · Üst kuşak sağ · Z | 2384.40..2438.40 ±0.10 | 2384.40..2438.40 | 0.00..0.00 | mm | 02 · P51 · Üst kuşak sağ · Z | AYNI |
| D194 | P52 · Üst enine kayıt 1 · X | 803.80..821.80 ±0.10 | 803.80..821.80 | 0.00..0.00 | mm | 02 · P52 · Üst enine kayıt 1 · X | AYNI |
| D195 | P52 · Üst enine kayıt 1 · Y | -40.20..1259.40 ±0.10 | -40.20..1259.40 | 0.00..0.00 | mm | 02 · P52 · Üst enine kayıt 1 · Y | AYNI |
| D196 | P52 · Üst enine kayıt 1 · Z | 2348.40..2438.40 ±0.10 | 2348.40..2438.40 | 0.00..0.00 | mm | 02 · P52 · Üst enine kayıt 1 · Z | AYNI |
| D197 | P53 · Üst enine kayıt 2 · X | 1616.60..1634.60 ±0.10 | 1616.60..1634.60 | 0.00..0.00 | mm | 02 · P53 · Üst enine kayıt 2 · X | AYNI |
| D198 | P53 · Üst enine kayıt 2 · Y | -40.20..1259.40 ±0.10 | -40.20..1259.40 | 0.00..0.00 | mm | 02 · P53 · Üst enine kayıt 2 · Y | AYNI |
| D199 | P53 · Üst enine kayıt 2 · Z | 2348.40..2438.40 ±0.10 | 2348.40..2438.40 | 0.00..0.00 | mm | 02 · P53 · Üst enine kayıt 2 · Z | AYNI |
