# DOĞRULAMA · Pnömatik mengene · r2

- Program: SolidCraft 0.53.0 (program kartı durumu: draft)
- Model: [mengene-r2.sc](mengene-r2.sc)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) r2
- Tarih: 2026-12-17
- Hazırlayan: verifier

Ayrı, başsız SolidCraft MCP oturumunda kayıtlı belgeyi açtım. Kaynak koordinatlarını korudum. +Y yukarı, +Z çatal yönüdür. [Ham ölçümler](measured-r2.json) ve [SolidCraft ölçüm çıktısı](verifier-r2-bodies.json) tam hassasiyettedir. SHA-256 `BEB8055F2A110931B7194FF3F33C9EC3B9DC75DB4E05827AA02ECA6AEE75885E`.

## Ölçüm tablosu

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | P01 hacim | 50098.6 | ±0.5% | 50098.5 | -0.1 | mm³ | GEÇTİ | measure P01 volume_mm3 |
| D2 | P01 merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | measure P01 center_of_mass X |
| D3 | P01 merkez Y | 16.58874 | ±0.508 | 16.59 | 0.00 | mm | GEÇTİ | measure P01 center_of_mass Y |
| D4 | P01 merkez Z | -63.26124 | ±0.508 | -63.26 | 0.00 | mm | GEÇTİ | measure P01 center_of_mass Z |
| D5 | P01 sınır X | -36.3728..36.3728 | ±0.127 | -36.37..36.37 | 0.00 / 0.00 | mm | GEÇTİ | measure P01 bbox X min ve maks |
| D6 | P01 sınır Y | 0..72.39 | ±0.127 | 0.00..72.39 | 0.00 / 0.00 | mm | GEÇTİ | measure P01 bbox Y min ve maks |
| D7 | P01 sınır Z | -107.188..0 | ±0.127 | -107.19..0.00 | 0.00 / 0.00 | mm | GEÇTİ | measure P01 bbox Z min ve maks |
| D8 | P02 hacim | 20667.8 | ±0.5% | 20667.8 | 0.0 | mm³ | GEÇTİ | measure P02 volume_mm3 |
| D9 | P02 merkez X | 0.01778 | ±0.508 | 0.02 | 0.00 | mm | GEÇTİ | measure P02 center_of_mass X |
| D10 | P02 merkez Y | 21.74494 | ±0.508 | 21.74 | 0.00 | mm | GEÇTİ | measure P02 center_of_mass Y |
| D11 | P02 merkez Z | -27.87396 | ±0.508 | -27.87 | 0.00 | mm | GEÇTİ | measure P02 center_of_mass Z |
| D12 | P02 sınır X | -32.1945..32.1945 | ±0.127 | -32.19..32.19 | 0.00 / 0.00 | mm | GEÇTİ | measure P02 bbox X min ve maks |
| D13 | P02 sınır Y | 3.0988..64.0588 | ±0.127 | 3.10..64.06 | 0.00 / 0.00 | mm | GEÇTİ | measure P02 bbox Y min ve maks |
| D14 | P02 sınır Z | -49.784..1.016 | ±0.127 | -49.78..1.02 | 0.00 / 0.00 | mm | GEÇTİ | measure P02 bbox Z min ve maks |
| D15 | P03 hacim | 21748.6 | ±0.5% | 21749.9 | 1.3 | mm³ | GEÇTİ | measure P03 volume_mm3 |
| D16 | P03 merkez X | -0.00254 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | measure P03 center_of_mass X |
| D17 | P03 merkez Y | 55.4228 | ±0.508 | 55.42 | 0.00 | mm | GEÇTİ | measure P03 center_of_mass Y |
| D18 | P03 merkez Z | 23.89124 | ±0.508 | 23.89 | 0.00 | mm | GEÇTİ | measure P03 center_of_mass Z |
| D19 | P03 sınır X | -9.1059..9.1059 | ±0.127 | -9.11..9.11 | 0.00 / 0.00 | mm | GEÇTİ | measure P03 bbox X min ve maks |
| D20 | P03 sınır Y | 42.7228..68.1228 | ±0.127 | 42.72..68.12 | 0.00 / 0.00 | mm | GEÇTİ | measure P03 bbox Y min ve maks |
| D21 | P03 sınır Z | -49.8602..90.58148 | ±0.127 | -49.86..90.58 | 0.00 / 0.00 | mm | GEÇTİ | measure P03 bbox Z min ve maks |
| D22 | P04 hacim | 5148.1 | ±0.5% | 5148.0 | -0.1 | mm³ | GEÇTİ | measure P04 volume_mm3 |
| D23 | P04 merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | measure P04 center_of_mass X |
| D24 | P04 merkez Y | 72.65416 | ±0.508 | 72.66 | 0.00 | mm | GEÇTİ | measure P04 center_of_mass Y |
| D25 | P04 merkez Z | -6.30682 | ±0.508 | -6.31 | 0.00 | mm | GEÇTİ | measure P04 center_of_mass Z |
| D26 | P04 sınır X | -7.2771..7.2771 | ±0.127 | -7.28..7.28 | 0.00 / 0.00 | mm | GEÇTİ | measure P04 bbox X min ve maks |
| D27 | P04 sınır Y | 47.5488..96.3168 | ±0.127 | 47.55..96.32 | 0.00 / 0.00 | mm | GEÇTİ | measure P04 bbox Y min ve maks |
| D28 | P04 sınır Z | -17.272..6.4008 | ±0.127 | -17.27..6.40 | 0.00 / 0.00 | mm | GEÇTİ | measure P04 bbox Z min ve maks |
| D29 | P05 hacim | 9456.3 | ±0.5% | 9456.4 | 0.1 | mm³ | GEÇTİ | measure P05 volume_mm3 |
| D30 | P05 merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | measure P05 center_of_mass X |
| D31 | P05 merkez Y | 57.75706 | ±0.508 | 57.76 | 0.00 | mm | GEÇTİ | measure P05 center_of_mass Y |
| D32 | P05 merkez Z | -9.398 | ±0.508 | -9.40 | 0.00 | mm | GEÇTİ | measure P05 center_of_mass Z |
| D33 | P05 sınır X | -13.462..13.462 | ±0.127 | -13.46..13.46 | 0.00 / 0.00 | mm | GEÇTİ | measure P05 bbox X min ve maks |
| D34 | P05 sınır Y | 15.7988..95.0468 | ±0.127 | 15.80..95.05 | 0.00 / 0.00 | mm | GEÇTİ | measure P05 bbox Y min ve maks |
| D35 | P05 sınır Z | -17.272..-1.524 | ±0.127 | -17.27..-1.52 | 0.00 / 0.00 | mm | GEÇTİ | measure P05 bbox Z min ve maks |
| D36 | P06 hacim | 22422.3 | ±0.5% | 22422.3 | 0.0 | mm³ | GEÇTİ | measure P06 volume_mm3 |
| D37 | P06 merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | measure P06 center_of_mass X |
| D38 | P06 merkez Y | 69.6722 | ±0.508 | 69.67 | 0.00 | mm | GEÇTİ | measure P06 center_of_mass Y |
| D39 | P06 merkez Z | -70.08622 | ±0.508 | -70.09 | 0.00 | mm | GEÇTİ | measure P06 center_of_mass Z |
| D40 | P06 sınır X | -8.001..8.001 | ±0.127 | -8.00..8.00 | 0.00 / 0.00 | mm | GEÇTİ | measure P06 bbox X min ve maks |
| D41 | P06 sınır Y | 46.2153..94.81058 | ±0.127 | 46.22..94.81 | 0.00 / 0.00 | mm | GEÇTİ | measure P06 bbox Y min ve maks |
| D42 | P06 sınır Z | -136.78408..-1.41732 | ±0.127 | -136.78..-1.42 | 0.00 / 0.00 | mm | GEÇTİ | measure P06 bbox Z min ve maks |
| D43 | P07 hacim | 255876.1 | ±0.5% | 255921.7 | 45.6 | mm³ | GEÇTİ | measure P07 volume_mm3 |
| D44 | P07 merkez X | 0.28194 | ±0.508 | 0.28 | 0.00 | mm | GEÇTİ | measure P07 center_of_mass X |
| D45 | P07 merkez Y | 50.2666 | ±0.508 | 50.27 | 0.00 | mm | GEÇTİ | measure P07 center_of_mass Y |
| D46 | P07 merkez Z | -137.23366 | ±0.508 | -137.23 | 0.00 | mm | GEÇTİ | measure P07 center_of_mass Z |
| D47 | P07 sınır X | -40.67556..40.67556 | ±0.127 | -40.68..40.68 | 0.00 / 0.00 | mm | GEÇTİ | measure P07 bbox X min ve maks |
| D48 | P07 sınır Y | 13.59154..91.31808 | ±0.127 | 13.59..91.32 | 0.00 / 0.00 | mm | GEÇTİ | measure P07 bbox Y min ve maks |
| D49 | P07 sınır Z | -206.51216..-75.97902 | ±0.127 | -206.51..-75.98 | 0.00 / 0.00 | mm | GEÇTİ | measure P07 bbox Z min ve maks |
| D50 | H1 hacim | 5103.2 | ±2% | 5091.7 | -11.5 | mm³ | GEÇTİ | measure H1 volume_mm3 |
| D51 | H1 merkez Y | 63.95466 | ±0.508 | 64.02 | 0.07 | mm | GEÇTİ | measure H1 center_of_mass Y |
| D52 | H1 merkez Z | 81.73974 | ±0.508 | 81.54 | -0.20 | mm | GEÇTİ | measure H1 center_of_mass Z |
| D53 | H1 sınır X | -7.112..7.112 | ±0.127 | -7.11..7.11 | 0.00 / 0.00 | mm | GEÇTİ | measure H1 bbox X min ve maks |
| D54 | H1 sınır Y | 31.1277..107.3277 | ±0.127 | 31.13..107.33 | 0.00 / 0.00 | mm | GEÇTİ | measure H1 bbox Y min ve maks |
| D55 | H1 sınır Z | 73.32218..89.74582 | ±0.127 | 73.32..89.75 | 0.00 / 0.00 | mm | GEÇTİ | measure H1 bbox Z min ve maks |
| D56 | H2-a hacim | 1053.0 | ±2% | 1053.1 | 0.1 | mm³ | GEÇTİ | measure H2-a volume_mm3 |
| D57 | H2-a merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | measure H2-a center_of_mass X |
| D58 | H2-a merkez Y | 66.34226 | ±0.508 | 66.34 | 0.00 | mm | GEÇTİ | measure H2-a center_of_mass Y |
| D59 | H2-a merkez Z | 81.534 | ±0.508 | 81.53 | 0.00 | mm | GEÇTİ | measure H2-a center_of_mass Z |
| D60 | H2-a sınır X | -11.90752..11.90752 | ±0.127 | -11.91..11.91 | 0.00 / 0.00 | mm | GEÇTİ | measure H2-a bbox X min ve maks |
| D61 | H2-a sınır Y | 63.0047..67.7799 | ±0.127 | 63.00..67.78 | 0.00 / 0.00 | mm | GEÇTİ | measure H2-a bbox Y min ve maks |
| D62 | H2-a sınır Z | 68.834..94.234 | ±0.127 | 68.83..94.23 | 0.00 / 0.00 | mm | GEÇTİ | measure H2-a bbox Z min ve maks |
| D63 | H2-b hacim | 1053.0 | ±2% | 1053.1 | 0.1 | mm³ | GEÇTİ | measure H2-b volume_mm3 |
| D64 | H2-b merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | measure H2-b center_of_mass X |
| D65 | H2-b merkez Y | 44.50334 | ±0.508 | 44.50 | 0.00 | mm | GEÇTİ | measure H2-b center_of_mass Y |
| D66 | H2-b merkez Z | 81.534 | ±0.508 | 81.53 | 0.00 | mm | GEÇTİ | measure H2-b center_of_mass Z |
| D67 | H2-b sınır X | -11.90752..11.90752 | ±0.127 | -11.91..11.91 | 0.00 / 0.00 | mm | GEÇTİ | measure H2-b bbox X min ve maks |
| D68 | H2-b sınır Y | 43.0657..47.8409 | ±0.127 | 43.07..47.84 | 0.00 / 0.00 | mm | GEÇTİ | measure H2-b bbox Y min ve maks |
| D69 | H2-b sınır Z | 68.834..94.234 | ±0.127 | 68.83..94.23 | 0.00 / 0.00 | mm | GEÇTİ | measure H2-b bbox Z min ve maks |
| D70 | H3-a hacim | 689.3 | ±2% | 689.5 | 0.2 | mm³ | GEÇTİ | measure H3-a volume_mm3 |
| D71 | H3-a merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | measure H3-a center_of_mass X |
| D72 | H3-a merkez Y | 70.5739 | ±0.508 | 70.57 | 0.00 | mm | GEÇTİ | measure H3-a center_of_mass Y |
| D73 | H3-a merkez Z | 81.534 | ±0.508 | 81.53 | 0.00 | mm | GEÇTİ | measure H3-a center_of_mass Z |
| D74 | H3-a sınır X | -7.112..7.112 | ±0.127 | -7.11..7.11 | 0.00 / 0.00 | mm | GEÇTİ | measure H3-a bbox X min ve maks |
| D75 | H3-a sınır Y | 67.7799..73.3679 | ±0.127 | 67.78..73.37 | 0.00 / 0.00 | mm | GEÇTİ | measure H3-a bbox Y min ve maks |
| D76 | H3-a sınır Z | 73.32218..89.74582 | ±0.127 | 73.32..89.75 | 0.00 / 0.00 | mm | GEÇTİ | measure H3-a bbox Z min ve maks |
| D77 | H3-b hacim | 689.3 | ±2% | 689.5 | 0.2 | mm³ | GEÇTİ | measure H3-b volume_mm3 |
| D78 | H3-b merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | measure H3-b center_of_mass X |
| D79 | H3-b merkez Y | 40.2717 | ±0.508 | 40.27 | 0.00 | mm | GEÇTİ | measure H3-b center_of_mass Y |
| D80 | H3-b merkez Z | 81.534 | ±0.508 | 81.53 | 0.00 | mm | GEÇTİ | measure H3-b center_of_mass Z |
| D81 | H3-b sınır X | -7.112..7.112 | ±0.127 | -7.11..7.11 | 0.00 / 0.00 | mm | GEÇTİ | measure H3-b bbox X min ve maks |
| D82 | H3-b sınır Y | 37.4777..43.0657 | ±0.127 | 37.48..43.07 | 0.00 / 0.00 | mm | GEÇTİ | measure H3-b bbox Y min ve maks |
| D83 | H3-b sınır Z | 73.32218..89.74582 | ±0.127 | 73.32..89.75 | 0.00 / 0.00 | mm | GEÇTİ | measure H3-b bbox Z min ve maks |
| D84 | H4 hacim | 486.9 | ±2% | 486.7 | -0.2 | mm³ | GEÇTİ | measure H4 volume_mm3 |
| D85 | H4 merkez X | 0 | ±0.508 | 0.00 | 0.00 | mm | GEÇTİ | measure H4 center_of_mass X |
| D86 | H4 merkez Y | 84.36864 | ±0.508 | 84.37 | 0.00 | mm | GEÇTİ | measure H4 center_of_mass Y |
| D87 | H4 merkez Z | -101.15042 | ±0.508 | -101.15 | 0.00 | mm | GEÇTİ | measure H4 center_of_mass Z |
| D88 | H4 sınır X | -5.21462..5.21462 | ±0.127 | -5.21..5.21 | 0.00 / 0.00 | mm | GEÇTİ | measure H4 bbox X min ve maks |
| D89 | H4 sınır Y | 79.74584..89.43848 | ±0.127 | 79.75..89.44 | 0.00 / 0.00 | mm | GEÇTİ | measure H4 bbox Y min ve maks |
| D90 | H4 sınır Z | -107.20578..-95.48114 | ±0.127 | -107.21..-95.48 | 0.00 / 0.00 | mm | GEÇTİ | measure H4 bbox Z min ve maks |
| D91 | P01 geçişli oval delik | 4 | 0 | 4 | 0 | adet | GEÇTİ | body_topology P01, iki taban yüzünde ikişer yay ve ikişer doğru ile kapanan çevrimler |
| D92 | P02 flanş deliği | 4 | 0 | 4 | 0 | adet | GEÇTİ | body_topology P02, Y silindirlerinde flanşın iki yüzündeki kapalı daire çifti |
| D93 | P03 mafsal deliği | 2 | 0 | 2 | 0 | adet | GEÇTİ | body_topology P03, X silindiri iki yan düzlemde halka oluşturuyor |
| D94 | P03 kör delik | 2 | 0 | 2 | 0 | adet | GEÇTİ | body_topology P03, her X silindiri bir yan yüz ve ayrı dip diskiyle sınırlı |
| D95 | P07 muylu | 2 | 0 | 2 | 0 | adet | GEÇTİ | body_topology P07, X eksenine paralel iki yandaki ayrı dış silindirik yüzler |
| D96 | P07 gömme baş | 3 | 0 | 3 | 0 | adet | GEÇTİ | body_topology P07, ön baş düzlemi ile altı düz oyuk duvarı arasındaki kenar grupları |
| D97 | P07 arka port | 2 | 0 | 2 | 0 | adet | GEÇTİ | body_topology P07, arka düzlemlerde havşa konisine komşu port ağızları |
| D98 | H4 halka | 7 | 0 | 7 | 0 | adet | GEÇTİ | body_topology H4, +X yarı kesitinde dairesel kenarların eksen sıralı yarıçaplarında yerel tepeler |
| V0 | katı sayısı | 13 | 0 | 13 | 0 | adet | GEÇTİ | measure, kapalı ve pozitif hacimli bağımsız gövdeler |
| V1 | hacim | 394492.6 | ±2108.583 | 394528.3 | 35.7 | mm³ | GEÇTİ | measure volume_mm3, temasları çıkarmadan toplam |
| V2 | sınır kutusu X | -40.67556..40.67556 | ±0.127 | -40.68..40.68 | 0.00 / 0.00 | mm | GEÇTİ | measure, bütün gövdelerin X alt ve üst sınırları |
| V3 | sınır kutusu Y | 0..107.3277 | ±0.127 | 0.00..107.33 | 0.00 / 0.00 | mm | GEÇTİ | measure, bütün gövdelerin Y alt ve üst sınırları |
| V4 | sınır kutusu Z | -206.51216..94.234 | ±0.127 | -206.51..94.23 | 0.00 / 0.00 | mm | GEÇTİ | measure, bütün gövdelerin Z alt ve üst sınırları |
| V5 | katı geçerliliği | 1 | 0 | 1 | 0 | adet | GEÇTİ | measure closed ve pozitif hacim, inspect_design çizelge hata ve uyarı taraması |

Sonuç: 104 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

## Kaynaktaki uyuşmazlıklar ve temaslar

H1 vida merkezinin X bileşeni -0.00196377 mm ölçüldü. Kaynak §6 hedefi +0.73152 ±0.508 mm olduğundan fark -0.73348377 mm ile **tolerans dışında**. DESIGN_SPEC §5.1 bu kontrolü D/V dışında tutuyor. H1 gövdesinin silindir ekseni X=-0.000000, Z=81.534000 mm.

Kesişimler toplam gövde hacminden düşülmedi. Kaynak H1/H3-a için somunun ölçülen 689.4841 mm³ hacminden büyük bir değer belirtiyor. Temasların sayısal kontrolü ayrı kayıttadır. §4.2 kapsamındaki P07 arka diş kesitleri R4 tasarım incelemesine aittir.

## Ek geometrik kontroller

- Montaj boyu V4 üst ve alt sınır farkıyla 300.745982 mm. Toplam yüzey alanı measure area_mm2 toplamıyla 126475.1648 mm².
- P03 alt düzlemi F51:start Y=45.427900 mm. Çatal açıklığı F51:l5 ve l8 düzlemleri arasında 10.210800 mm. İç yayların Z merkez farkı 59.719983 mm, hedef 59.7154 mm.
- P06 ana silindir çapı 15.999968 mm. Eksenin Y ve Z bileşenlerinden atan2 ile eğim 16.086085°. H4 yarı kesitinde çevresel tepelerin yarıçapları 5.00126, 5.0292, 5.05968, 5.09016, 5.12064, 5.14858, 5.17906 mm.
- Çizelgedeki 172 özellikte inspect_design hata veya uyarı bildirmedi. Model parametreleri değiştirilmedi. D/V tablosu helis geometrisinin tamamına ya da hareket sırasındaki temaslara onay vermez.

### Taban ve flanş delikleri

body_topology üzerinden Y silindirlerinin her birini ayrı okudum. P01'de iki satır bir oval deliğin uç yaylarını gösterir.

| Yüz | X (mm) | Z (mm) | Çap (mm) | Y aralığı (mm) |
|---|---:|---:|---:|---|
| F11:side:a1 | 22.682200 | -9.652000 | 8.636000 | -0.000000 … 3.098800 |
| F11:side:a2 | 22.606000 | -9.652000 | 8.636000 | -0.000000 … 3.098800 |
| F13:side:a1 | 22.682200 | -41.402000 | 8.636000 | -0.000000 … 3.098800 |
| F13:side:a2 | 22.606000 | -41.402000 | 8.636000 | -0.000000 … 3.098800 |
| F15:side:a1 | -22.606000 | -9.652000 | 8.636000 | -0.000000 … 3.098800 |
| F15:side:a2 | -22.682200 | -9.652000 | 8.636000 | -0.000000 … 3.098800 |
| F17:side:a1 | -22.606000 | -41.402000 | 8.636000 | -0.000000 … 3.098800 |
| F17:side:a2 | -22.682200 | -41.402000 | 8.636000 | -0.000000 … 3.098800 |
| F26:side | -22.682200 | -9.652000 | 8.636000 | 3.098800 … 6.197600 |
| F27:side | -22.682200 | -41.402000 | 8.636000 | 3.098800 … 6.197600 |
| F39:side | 22.682200 | -41.402000 | 8.636000 | 3.098800 … 6.197600 |
| F38:side | 22.682200 | -9.652000 | 8.636000 | 3.098800 … 6.197600 |

### Mafsal eksenleri

| Gövde | Yüz | Y (mm) | Z (mm) | Çap (mm) |
|---|---|---:|---:|---:|
| P02 | F28:side | 23.672800 | -9.398000 | 6.350000 |
| P02 | F44:side | 55.422800 | -41.148000 | 6.426200 |
| P03 | F54:side | 55.422800 | -41.148000 | 9.601200 |
| P03 | F55:side | 55.422800 | -9.398000 | 9.601200 |
| P04 | F65:side | 55.422800 | -9.398000 | 6.426200 |
| P04 | F66:side | 87.172800 | -9.398000 | 9.550400 |
| P05 | F75:side | 87.172800 | -9.398000 | 9.550400 |
| P05 | F80:side | 23.672800 | -9.398000 | 6.350000 |
| P06 | F92:side | 87.172800 | -9.398000 | 9.550400 |
