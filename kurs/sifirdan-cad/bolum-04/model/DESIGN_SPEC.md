# DESIGN_SPEC · Pnömatik kollu mengene · SolidCraft · r2

17 Aralık 2026 · spec-writer · [Özgün istek](REQUEST.md) · [Yapım tarifi](girdi/spec.md)

## 1 · Amaç ve bağlam

GitHub güncellemesinden sonra SolidCraft penceresinde MCP üzerinden aşamalı olarak kurulacak kapalı mengene. Taban tezgâha oturur. Silindirin mili bağlantı kollarıyla çatallı baskı kolunu sürer. Ayar vidası çatalın ucundadır. Tek belgede ayrı gövdeleri koru. Buradaki değerler model kurulmadan önce belirlenen hedeflerdir.

Kaynağın §1–5 bölümlerindeki tüm profil noktaları, yay yönleri, delik ve birleştirme tarifleri, yerel eksenler ve örnek konumları bu şartnamenin parçasıdır. §7 uyarınca katalogla çelişkide üç boyutlu tarif önceliklidir. Aşağıdaki denetim listesi bu tarifin yerini almaz.

## 2 · Gereksinimler

| id | gereksinim | nasıl kontrol edilir | kaynak |
|---|---|---|---|
| R1 | Güncel klonda yeni SolidCraft belgesi, ekranda aşamalı kurulum, kapalı konum, 11 tür ve 13 ayrı geçerli katı | Git revizyonu, MCP bağlantısı ve aşama kayıtları, dosyayı yeniden açma, V0–V5, tüm D satırları | REQUEST.md ve §1–3, §6 |
| R2 | P01 kanalında farklı merkezli bükümler, iki iç yatak ve dört kısa oval delik. P02 iki asimetrik köşebent, sağ eğik disk ve birleşik perçin içerir | D1–D14, §4.1 montaj delikleri, X yönlü kesitte göbekler ve perçin, sağ yanakta delik ve disk kontrolü | §4 P01 F1–4 ve P02 F1–6 |
| R3 | P03 açık çatal uçlu, delikli ve iki farklı kör delikli. P04 kanalda alt ek parça ve üst oyuk var. P05 iki kademeli şerit ve iki birleşik pimden oluşur | D15–D35, §4.1 mafsal eksenleri, çatal kesiti, boş ara mafsal ve karşılıklı pim başları | §2, §4 P03–P05 |
| R4 | P06 düzleştirilmiş küresel uçlu mil. P07 tek gövdede oluklu tüp, blok, kör yuva, iki muylu, üç gömme baş, ön konik port ve iki sağ helisli konik arka port içerir | D36–D49, §4.1 silindir ekseni, eksenel ve enine kesitlerde iki T ve iki anahtar deliği oluğu ile portların diş ve dip profilleri. §4.2 uyarınca üst portun +X tarafında k=22 kök merkezi ve her iki portun konik dişleri CAD kesitinde elle doğrulanır. | §1, §4 P06–P07, RV1-01 |
| R5 | H1 altıgen baş aşağıda, sağ helis dişli. H2-a/b ters yönlü eyer rondelaları, H3-a/b iki yüzü pahlı düz delikli somunlar. H4 yedi halkalı alyan tapa | D50–D90, §4.1 vida ekseninde sıralama, helis ilerlemesi, halkalar, oturma düzlemleri ve §5.1 kaynak farkları | §4 H1–H4, §5–7 |
| R6 | Kaynağın eksik bıraktığı kol-bağ pimi, piston, iç hava yolları, silindir iç boşluğu, contalar, kauçuk uç ve montaj vidaları eklenmez. Verilmiş temaslar korunur | Kesitte açık kol-bağ deliklerini ve yalnız mil için açılmış kör yuvayı kontrol et. §5.1 çiftlerini ayrı ölç. Açık poz veya hareket oturumu gerekmiyor | §2, §5, §7 |

## 3 · Orijin ve eksenler

Kaynak koordinatları 25.4 ile çarpılarak mm'ye çevrilir. Modeli döndürme. +Y yukarı, Y=0 tezgâh, Z=0 taban ön yüzü, +Z çatal, −Z silindir, X=0 orta düzlem. C başlangıcı (0, 61.976, −96.774) mm. U=(1,0,0), V=(0,0.960846,−0.277081), W=(0,0.277081,0.960846). P06 başlangıcı (0,87.1728,−9.398) mm. §5 tablosundaki donanım yerleşimlerini aynen kullan. +Y görünümü için kamerayı ayarla.

## 4 · Boyut tablosu

Kaynağın §6 yeniden kurma ölçütleri uygulanır. Her sınırın iki ucu ayrı ayrı ±0.127 mm, her hacim merkezi bileşeni ±0.508 mm içinde olmalıdır. H1 merkezinin X bileşeninde §5.1 çelişkisi ayrıca raporlanır. Kütle merkezleri eşit yoğunluk içindir. Değerleri SolidCraft'ta gövde bazında al. Parametre sütununda doğrulama için türetilmiş büyüklük adları bulunur. Boyutları §4 profilleri ve §5 yerleşimleri sürer.

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D1 | P01 hacim | 50098.6 | ±0.5% | mm³ | Gövde hacmi | `p01_volume` | §6 |
| D2 | P01 merkez X | 0 | ±0.508 | mm | Gövde hacim merkezi X | `p01_com_x` | §6 |
| D3 | P01 merkez Y | 16.58874 | ±0.508 | mm | Gövde hacim merkezi Y | `p01_com_y` | §6 |
| D4 | P01 merkez Z | -63.26124 | ±0.508 | mm | Gövde hacim merkezi Z | `p01_com_z` | §6 |
| D5 | P01 sınır X | -36.3728..36.3728 | ±0.127 | mm | Gövde kutusu X min ve maks | `p01_bbox_x` | §6 |
| D6 | P01 sınır Y | 0..72.39 | ±0.127 | mm | Gövde kutusu Y min ve maks | `p01_bbox_y` | §6 |
| D7 | P01 sınır Z | -107.188..0 | ±0.127 | mm | Gövde kutusu Z min ve maks | `p01_bbox_z` | §6 |
| D8 | P02 hacim | 20667.8 | ±0.5% | mm³ | Gövde hacmi | `p02_volume` | §6 |
| D9 | P02 merkez X | 0.01778 | ±0.508 | mm | Gövde hacim merkezi X | `p02_com_x` | §6 |
| D10 | P02 merkez Y | 21.74494 | ±0.508 | mm | Gövde hacim merkezi Y | `p02_com_y` | §6 |
| D11 | P02 merkez Z | -27.87396 | ±0.508 | mm | Gövde hacim merkezi Z | `p02_com_z` | §6 |
| D12 | P02 sınır X | -32.1945..32.1945 | ±0.127 | mm | Gövde kutusu X min ve maks | `p02_bbox_x` | §6 |
| D13 | P02 sınır Y | 3.0988..64.0588 | ±0.127 | mm | Gövde kutusu Y min ve maks | `p02_bbox_y` | §6 |
| D14 | P02 sınır Z | -49.784..1.016 | ±0.127 | mm | Gövde kutusu Z min ve maks | `p02_bbox_z` | §6 |
| D15 | P03 hacim | 21748.6 | ±0.5% | mm³ | Gövde hacmi | `p03_volume` | §6 |
| D16 | P03 merkez X | -0.00254 | ±0.508 | mm | Gövde hacim merkezi X | `p03_com_x` | §6 |
| D17 | P03 merkez Y | 55.4228 | ±0.508 | mm | Gövde hacim merkezi Y | `p03_com_y` | §6 |
| D18 | P03 merkez Z | 23.89124 | ±0.508 | mm | Gövde hacim merkezi Z | `p03_com_z` | §6 |
| D19 | P03 sınır X | -9.1059..9.1059 | ±0.127 | mm | Gövde kutusu X min ve maks | `p03_bbox_x` | §6 |
| D20 | P03 sınır Y | 42.7228..68.1228 | ±0.127 | mm | Gövde kutusu Y min ve maks | `p03_bbox_y` | §6 |
| D21 | P03 sınır Z | -49.8602..90.58148 | ±0.127 | mm | Gövde kutusu Z min ve maks | `p03_bbox_z` | §6 |
| D22 | P04 hacim | 5148.1 | ±0.5% | mm³ | Gövde hacmi | `p04_volume` | §6 |
| D23 | P04 merkez X | 0 | ±0.508 | mm | Gövde hacim merkezi X | `p04_com_x` | §6 |
| D24 | P04 merkez Y | 72.65416 | ±0.508 | mm | Gövde hacim merkezi Y | `p04_com_y` | §6 |
| D25 | P04 merkez Z | -6.30682 | ±0.508 | mm | Gövde hacim merkezi Z | `p04_com_z` | §6 |
| D26 | P04 sınır X | -7.2771..7.2771 | ±0.127 | mm | Gövde kutusu X min ve maks | `p04_bbox_x` | §6 |
| D27 | P04 sınır Y | 47.5488..96.3168 | ±0.127 | mm | Gövde kutusu Y min ve maks | `p04_bbox_y` | §6 |
| D28 | P04 sınır Z | -17.272..6.4008 | ±0.127 | mm | Gövde kutusu Z min ve maks | `p04_bbox_z` | §6 |
| D29 | P05 hacim | 9456.3 | ±0.5% | mm³ | Gövde hacmi | `p05_volume` | §6 |
| D30 | P05 merkez X | 0 | ±0.508 | mm | Gövde hacim merkezi X | `p05_com_x` | §6 |
| D31 | P05 merkez Y | 57.75706 | ±0.508 | mm | Gövde hacim merkezi Y | `p05_com_y` | §6 |
| D32 | P05 merkez Z | -9.398 | ±0.508 | mm | Gövde hacim merkezi Z | `p05_com_z` | §6 |
| D33 | P05 sınır X | -13.462..13.462 | ±0.127 | mm | Gövde kutusu X min ve maks | `p05_bbox_x` | §6 |
| D34 | P05 sınır Y | 15.7988..95.0468 | ±0.127 | mm | Gövde kutusu Y min ve maks | `p05_bbox_y` | §6 |
| D35 | P05 sınır Z | -17.272..-1.524 | ±0.127 | mm | Gövde kutusu Z min ve maks | `p05_bbox_z` | §6 |
| D36 | P06 hacim | 22422.3 | ±0.5% | mm³ | Gövde hacmi | `p06_volume` | §6 |
| D37 | P06 merkez X | 0 | ±0.508 | mm | Gövde hacim merkezi X | `p06_com_x` | §6 |
| D38 | P06 merkez Y | 69.6722 | ±0.508 | mm | Gövde hacim merkezi Y | `p06_com_y` | §6 |
| D39 | P06 merkez Z | -70.08622 | ±0.508 | mm | Gövde hacim merkezi Z | `p06_com_z` | §6 |
| D40 | P06 sınır X | -8.001..8.001 | ±0.127 | mm | Gövde kutusu X min ve maks | `p06_bbox_x` | §6 |
| D41 | P06 sınır Y | 46.2153..94.81058 | ±0.127 | mm | Gövde kutusu Y min ve maks | `p06_bbox_y` | §6 |
| D42 | P06 sınır Z | -136.78408..-1.41732 | ±0.127 | mm | Gövde kutusu Z min ve maks | `p06_bbox_z` | §6 |
| D43 | P07 hacim | 255876.1 | ±0.5% | mm³ | Gövde hacmi | `p07_volume` | §6 |
| D44 | P07 merkez X | 0.28194 | ±0.508 | mm | Gövde hacim merkezi X | `p07_com_x` | §6 |
| D45 | P07 merkez Y | 50.2666 | ±0.508 | mm | Gövde hacim merkezi Y | `p07_com_y` | §6 |
| D46 | P07 merkez Z | -137.23366 | ±0.508 | mm | Gövde hacim merkezi Z | `p07_com_z` | §6 |
| D47 | P07 sınır X | -40.67556..40.67556 | ±0.127 | mm | Gövde kutusu X min ve maks | `p07_bbox_x` | §6 |
| D48 | P07 sınır Y | 13.59154..91.31808 | ±0.127 | mm | Gövde kutusu Y min ve maks | `p07_bbox_y` | §6 |
| D49 | P07 sınır Z | -206.51216..-75.97902 | ±0.127 | mm | Gövde kutusu Z min ve maks | `p07_bbox_z` | §6 |
| D50 | H1 hacim | 5103.2 | ±2% | mm³ | Gövde hacmi | `h1_volume` | §6 |
| D51 | H1 merkez Y | 63.95466 | ±0.508 | mm | Gövde hacim merkezi Y | `h1_com_y` | §6 |
| D52 | H1 merkez Z | 81.73974 | ±0.508 | mm | Gövde hacim merkezi Z | `h1_com_z` | §6 |
| D53 | H1 sınır X | -7.112..7.112 | ±0.127 | mm | Gövde kutusu X min ve maks | `h1_bbox_x` | §6 |
| D54 | H1 sınır Y | 31.1277..107.3277 | ±0.127 | mm | Gövde kutusu Y min ve maks | `h1_bbox_y` | §6 |
| D55 | H1 sınır Z | 73.32218..89.74582 | ±0.127 | mm | Gövde kutusu Z min ve maks | `h1_bbox_z` | §6 |
| D56 | H2-a hacim | 1053.0 | ±2% | mm³ | Gövde hacmi | `h2_a_volume` | §6 |
| D57 | H2-a merkez X | 0 | ±0.508 | mm | Gövde hacim merkezi X | `h2_a_com_x` | §6 |
| D58 | H2-a merkez Y | 66.34226 | ±0.508 | mm | Gövde hacim merkezi Y | `h2_a_com_y` | §6 |
| D59 | H2-a merkez Z | 81.534 | ±0.508 | mm | Gövde hacim merkezi Z | `h2_a_com_z` | §6 |
| D60 | H2-a sınır X | -11.90752..11.90752 | ±0.127 | mm | Gövde kutusu X min ve maks | `h2_a_bbox_x` | §6 |
| D61 | H2-a sınır Y | 63.0047..67.7799 | ±0.127 | mm | Gövde kutusu Y min ve maks | `h2_a_bbox_y` | §6 |
| D62 | H2-a sınır Z | 68.834..94.234 | ±0.127 | mm | Gövde kutusu Z min ve maks | `h2_a_bbox_z` | §6 |
| D63 | H2-b hacim | 1053.0 | ±2% | mm³ | Gövde hacmi | `h2_b_volume` | §6 |
| D64 | H2-b merkez X | 0 | ±0.508 | mm | Gövde hacim merkezi X | `h2_b_com_x` | §6 |
| D65 | H2-b merkez Y | 44.50334 | ±0.508 | mm | Gövde hacim merkezi Y | `h2_b_com_y` | §6 |
| D66 | H2-b merkez Z | 81.534 | ±0.508 | mm | Gövde hacim merkezi Z | `h2_b_com_z` | §6 |
| D67 | H2-b sınır X | -11.90752..11.90752 | ±0.127 | mm | Gövde kutusu X min ve maks | `h2_b_bbox_x` | §6 |
| D68 | H2-b sınır Y | 43.0657..47.8409 | ±0.127 | mm | Gövde kutusu Y min ve maks | `h2_b_bbox_y` | §6 |
| D69 | H2-b sınır Z | 68.834..94.234 | ±0.127 | mm | Gövde kutusu Z min ve maks | `h2_b_bbox_z` | §6 |
| D70 | H3-a hacim | 689.3 | ±2% | mm³ | Gövde hacmi | `h3_a_volume` | §6 |
| D71 | H3-a merkez X | 0 | ±0.508 | mm | Gövde hacim merkezi X | `h3_a_com_x` | §6 |
| D72 | H3-a merkez Y | 70.5739 | ±0.508 | mm | Gövde hacim merkezi Y | `h3_a_com_y` | §6 |
| D73 | H3-a merkez Z | 81.534 | ±0.508 | mm | Gövde hacim merkezi Z | `h3_a_com_z` | §6 |
| D74 | H3-a sınır X | -7.112..7.112 | ±0.127 | mm | Gövde kutusu X min ve maks | `h3_a_bbox_x` | §6 |
| D75 | H3-a sınır Y | 67.7799..73.3679 | ±0.127 | mm | Gövde kutusu Y min ve maks | `h3_a_bbox_y` | §6 |
| D76 | H3-a sınır Z | 73.32218..89.74582 | ±0.127 | mm | Gövde kutusu Z min ve maks | `h3_a_bbox_z` | §6 |
| D77 | H3-b hacim | 689.3 | ±2% | mm³ | Gövde hacmi | `h3_b_volume` | §6 |
| D78 | H3-b merkez X | 0 | ±0.508 | mm | Gövde hacim merkezi X | `h3_b_com_x` | §6 |
| D79 | H3-b merkez Y | 40.2717 | ±0.508 | mm | Gövde hacim merkezi Y | `h3_b_com_y` | §6 |
| D80 | H3-b merkez Z | 81.534 | ±0.508 | mm | Gövde hacim merkezi Z | `h3_b_com_z` | §6 |
| D81 | H3-b sınır X | -7.112..7.112 | ±0.127 | mm | Gövde kutusu X min ve maks | `h3_b_bbox_x` | §6 |
| D82 | H3-b sınır Y | 37.4777..43.0657 | ±0.127 | mm | Gövde kutusu Y min ve maks | `h3_b_bbox_y` | §6 |
| D83 | H3-b sınır Z | 73.32218..89.74582 | ±0.127 | mm | Gövde kutusu Z min ve maks | `h3_b_bbox_z` | §6 |
| D84 | H4 hacim | 486.9 | ±2% | mm³ | Gövde hacmi | `h4_volume` | §6 |
| D85 | H4 merkez X | 0 | ±0.508 | mm | Gövde hacim merkezi X | `h4_com_x` | §6 |
| D86 | H4 merkez Y | 84.36864 | ±0.508 | mm | Gövde hacim merkezi Y | `h4_com_y` | §6 |
| D87 | H4 merkez Z | -101.15042 | ±0.508 | mm | Gövde hacim merkezi Z | `h4_com_z` | §6 |
| D88 | H4 sınır X | -5.21462..5.21462 | ±0.127 | mm | Gövde kutusu X min ve maks | `h4_bbox_x` | §6 |
| D89 | H4 sınır Y | 79.74584..89.43848 | ±0.127 | mm | Gövde kutusu Y min ve maks | `h4_bbox_y` | §6 |
| D90 | H4 sınır Z | -107.20578..-95.48114 | ±0.127 | mm | Gövde kutusu Z min ve maks | `h4_bbox_z` | §6 |
| D91 | P01 geçişli oval delik | 4 | 0 | adet | Taban iki yüzüne açılan oval çevrimleri say | `p01_slots` | §4 P01 F4 |
| D92 | P02 flanş deliği | 4 | 0 | adet | İki flanşın geçişli silindirik deliklerini say | `p02_holes` | §4 P02 F4 |
| D93 | P03 mafsal deliği | 2 | 0 | adet | X yönünde iki yüze açık delikleri say | `p03_bores` | §4 P03 F3 |
| D94 | P03 kör delik | 2 | 0 | adet | Ayrı X yönlü dipleri say | `p03_blind` | §4 P03 F3 |
| D95 | P07 muylu | 2 | 0 | adet | Karşılıklı dış mil yüzlerini say | `p07_pins` | §4 P07 F6 |
| D96 | P07 gömme baş | 3 | 0 | adet | Ön yüzde altıgen oyuklu başları say | `p07_heads` | §4 P07 F7 |
| D97 | P07 arka port | 2 | 0 | adet | Arka iki düzlükte portları say | `p07_ports` | §4 P07 F9 |
| D98 | H4 halka | 7 | 0 | adet | Boyuna yarı kesitte sırtları say | `h4_rings` | §4 H4 |

### 4.1 · İşlevsel kontrol noktaları

Aşağıdaki noktalar §4–6 yapım tarifinden alınmıştır. CAD yüzlerinden ve kesitlerinden her örneği ayrı sorgula, farkları kaydet. Kaynak bu yerel ölçüler için ayrıca imalat toleransı vermiyor. Montaj ölçüsünü veya merkez toleransını tekil deliklere uygulama. Ölçülerin birimi mm'dir.

| Örnek | X | Z | Çap veya genişlik | Yön ve yöntem |
|---|---|---|---|---|
| P01 | −22.606 ve −22.6822 | -9.652 | 8.636 | Y eksenli iki yarım yayın merkez ve çapları |
| P01 | 22.606 ve 22.6822 | -9.652 | 8.636 | Y eksenli iki yarım yayın merkez ve çapları |
| P01 | −22.606 ve −22.6822 | -41.402 | 8.636 | Y eksenli iki yarım yayın merkez ve çapları |
| P01 | 22.606 ve 22.6822 | -41.402 | 8.636 | Y eksenli iki yarım yayın merkez ve çapları |
| P02 | −22.6822 | -9.652 | 8.636 | Y eksenli silindirin merkez ve çapı |
| P02 | 22.6822 | -9.652 | 8.636 | Y eksenli silindirin merkez ve çapı |
| P02 | −22.6822 | -41.402 | 8.636 | Y eksenli silindirin merkez ve çapı |
| P02 | 22.6822 | -41.402 | 8.636 | Y eksenli silindirin merkez ve çapı |

- P01 dış genişlik 72.7456, boy 107.188, sac 3.0988. Karşı yüz ve taban düzlemlerini sorgula. Delik merkez aralıkları Z boyunca 31.75, X boyunca P02 üzerinde 45.3644, P01 oval orta noktaları arasında 45.2882.
- X yönlü mafsal eksenlerini (Y,Z) olarak oku. P02–P03 (55.4228,−41.148), P03–P04 (55.4228,−9.398), P05 alt (23.6728,−9.398), P05 üst (87.1728,−9.398). Pimlerin P02 ve P05 ile tek parça olduğunu denetle.
- P03 alt düzlem Y=45.4279, uç Z=90.58148. İç yüzler arasında 10.2108, iç uç yay merkezleri arasında 59.7154. P04 tepe Y=96.3168. H1 ekseni X=0 ve Z=81.534, başın altı Y=31.1277. H1 sağ helis adımı 1.5875, kesitte kök ve tepe düzlüklerini kontrol et.
- P06 ve P07 ortak mil çapı 15.999968. Merkez hattı C ve P06 başlangıçlarından geçer. Eksen eğimi atan2(25.1968,87.376) ≈ 16.0861°. İki arka portta sağ helis adımı 0.9407398 ve koni yarı açısı 1.783°. Üst portta +X kök merkezi h=0.28194 + 0.9407398 k, faz payı ±0.0508. İkinci portun fazı ve H1 diş giriş-çıkış geçişi §7'de serbest bırakılmıştır. Uygulamayı kaydet.
- Tüm montajın boyunu uç düzlemlerinden çıkar. Hedef 300.74616. Dış sınırları V2–V4 ile karşılaştır.

### 4.2 · R4 için zorunlu kesit kontrolü · RV1-01

P07 F9 için h, silindir ekseninden ilgili portun dış yönüne doğru ölçülür. Üst portun eksenini içeren ve global +X yönünde uzanan yarı kesitte k=22 diş kökü düzlüğünün iki ucunu belirle. Uçların h değerlerinin ortalamasını kaydet. Kaynak hedefi (0.0111 + 22 × 0.037037) × 25.4 = **20.9782156 mm**, faz toleransı ±0.002 × 25.4 = **±0.0508 mm**. Kabul aralığı 20.9274156–21.0290156 mm. Aynı kesitte iki komşu köke olan adımları da ölç. Eğik portun başlangıç fazı serbesttir.

İki arka portun her birinde eksenel kesitten kök ve tepe yarıçaplarını farklı h seviyelerinde ölç. Giriş pahını ve dip omzunu dışarıda bırak. 18.29816–25.00122 mm diş bölgesinde kök için 5.35178 − (25.00122 − h) × tan(1.783°), tepe için 4.72948 − (25.00122 − h) × tan(1.783°) hedeflerini kullan. Profil açısını 60°, her düzlüğün genişliğini adımın 1/8'i ile karşılaştır. Kesit kanıtlarını, ölçümleri ve farkları incelemenin R4 bölümünde bildir. Faz toleransı yalnızca üst portun kök merkezine uygulanır.

## 5 · Beklenen değerler (model öncesi hesap)

| id | büyüklük | beklenen | tolerans | birim | nasıl ölçülür |
|---|---|---|---|---|---|
| V0 | katı sayısı | 13 | 0 | adet | Bağımsız geçerli katıları say |
| V1 | hacim | 394492.6 | ±2108.583 | mm³ | Ayrı katı hacimlerini topla |
| V2 | sınır kutusu X | -40.67556..40.67556 | ±0.127 | mm | Tüm katılarda X uçları |
| V3 | sınır kutusu Y | 0..107.3277 | ±0.127 | mm | Tüm katılarda Y uçları |
| V4 | sınır kutusu Z | -206.51216..94.234 | ±0.127 | mm | Tüm katılarda Z uçları |
| V5 | katı geçerliliği | 1 | 0 | adet | Çekirdekte tüm katılar geçerliyse 1, aksi halde 0 |

Kaynak §6 değerleriyle 7 + 1 + 2 + 2 + 1 = 13 katı. Kesimleri içeren net hacimlerin toplamı alınır, temaslar çıkarılmaz.

- P01–P07 toplamı 50098.6 + 20667.8 + 21748.6 + 5148.1 + 9456.3 + 22422.3 + 255876.1 = 385417.8 mm³.
- Donanım toplamı 5103.2 + 2 × 1053 + 2 × 689.3 + 486.9 = 9074.7 mm³.
- Yuvarlanmış satırlar 394492.5 mm³ eder, §6 toplamı 394492.6 mm³ kullanılır. V1 sınırı 0.005 × 385417.8 + 0.02 × 9074.7 = 2108.583 mm³. Her gövdenin kendi sınırı ayrıca geçerlidir.
- X uçları P07 muylularından, Y alt P01 tabanından ve Y üst H1 ucundan, Z alt P07 arkasından ve Z üst H2 dış çemberinden gelir. 94.234 − (−206.51216) = 300.74616 mm.
- Tanısal toplam alan 126444.1 mm², eşit yoğunlukta montaj merkezi (0.19304,46.61916,−99.82708) mm. Yüz adetleri bilgi amaçlıdır.

### 5.1 · Çelişkiler ve temaslar

1. H1 merkez X hedefi +0.73152 ±0.508 mm olarak verilmiş. Bu değeri ayrıca ölç ve farkı açıkça yaz. İdeal helis boyu 69.85 / 1.5875 = 44 tam devir olduğundan tam periyotların yan momenti sıfırdır. Bir hatve ve uç pahı boyunca tüm kesitin tek tarafa taşındığı kaba üst sınır dahi π × 4.7625³ × (1.5875 + 1.19126) / 5103.2 ≈ 0.185 mm'dir. Kesin çıkış şekli bilinmiyor. Vidayı kaydırmadan tarif edilen eksen ve helisi koru. Bu tanısal farkı raporda geçer sayma.
2. H1 ile H3-a için aktarılan 701.1 mm³ kesişim, 689.3 mm³ somunun tüm hacmini aşıyor. Tam silindirik zarf sınırı π × (4.7625² − 3.90144²) × 5.588 ≈ 130.965 mm³. Bu yüzden geometriyi bu kesişime zorlamadan kaynaktaki baş, boğaz ve düz delik ölçülerini koru. Diğer tanısal hedefler H1/H3-b 38.4, H4/P07 67.2, P01/P02 0.74, P04/P05 6.04 mm³. Kalan çiftlerde 8 mm³ ve üstü kesişimi araştır.
3. H4 üst merkezinin §5 tablosundaki Y ve Z konumu ile C dönüşümü arasında yuvarlama kaynaklı 0.0003 mm'den küçük fark vardır. Ön blok üstüyle aynı düzlemde kalması için C içinde (0, 26.500074, 1.99898) mm kullan.

## 6 · Malzeme ve üretim

§3 malzeme tahminleri ve kapasite bilgisi geometrik doğrulamaya girdi değildir. Üretim, mukavemet hesabı, renk ve kütle tayini kapsam dışıdır.

## 7 · İlgili bilgi kartları

Tüm yapım ölçüleri ve yeniden kurma hedefleri doğrudan girdi/spec.md dosyasındandır. Yeni bağlantı elemanı seçimi veya imalat tasarımı yapılmıyor. Bilgi kartından sayısal veri alınmadı.

## 8 · Açık sorular

| id | soru | cevap gelmezse varsayım | kritik mi |
|---|---|---|---|

## 9 · Değişiklik geçmişi

| tarih | revizyon | değişiklik |
|---|---|---|
| 2026-12-17 | r1 | Kaynağın kapalı konumu ve tüm gövde hedefleri işlendi. §5.1'deki uyuşmazlıklarda açık yapım tarifi esas alındı. |
| 2026-12-17 | r2 | RV1-01 bulgusu üzerine P07 F9 üst port fazı ve iki arka portun konik diş profili için zorunlu R4 kesit kontrolü ayrıntılandırıldı. D ve V satırları korundu. |
