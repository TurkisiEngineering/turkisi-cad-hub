# Görünüşler ve kesitler · seramik-karo · r1

- Program: build123d 0.14.0 (program kartı draft)
- Model: [seramik-karo-r1.py](seramik-karo-r1.py)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · R1
- Tarih: 2026-12-15
- Hazırlayan: renderer

[X = 110 mm kesiti](views/seramik-karo-r1-kesit-x110.png), dört kabartma kotunu tek profilde gösterir. Tablodaki **pafta kotu** en düşük görünen ön yüzden, **kalınlık** düz arka yüzden ölçülür. Harfler [A–H bölge tablosuna](PARAM_TABLE.md) karşılık gelir.

| Dosya | Görünüş | Bakış yönü | Kesit düzlemi | İlgili satır | Not |
|---|---|---|---|---|---|
| [İzometrik](views/seramik-karo-r1-izo.png) | İzometrik | (+X, −Y, +Z) köşesinden merkeze | — | D18–D25 | Ortografik, temsili seramik rengi |
| [Üst](views/seramik-karo-r1-ust.png) | Üst | −Z | — | D1–D39 | X sağa, Y yukarı. Dört rengin kot ve kalınlık karşılıkları sağda |
| [Ön](views/seramik-karo-r1-on.png) | Ön | +Y | — | D1, D5–D7, D20, D24, D25 | X sağa, Z yukarı |
| [Sağ](views/seramik-karo-r1-sag.png) | Sağ | −X | — | D2, D8–D11, D20–D22, D25 | Y sağa, Z yukarı |
| [Dört kot](views/seramik-karo-r1-kesit-x110.png) | Düşey | −X | X = 110 mm | D19–D22, D25, D36–D39 | Artan Y boyunca C, H, B, D, E. Kotlar ile arkadan kalınlıklar ayrı sütunlarda |
| [Orta kabartma](views/seramik-karo-r1-kesit-y95.png) | Düşey | +Y | Y = 95 mm | D16, D21, D23, D24, D28 | Artan X boyunca G, F, D |
| [Yüksek bölgeler](views/seramik-karo-r1-kesit-z10.png) | Yatay | −Z | Z = 10 mm | D18–D25, D36–D39 | Taralı alanlar E, F, G, H. Diğer yüzler kesit düzleminin altında |

## Üretim ve kontrol

Yedi PNG'nin her biri 2100 × 1400 pikseldir. [Görünüş betiği](kontrol/gorunumler.py), build123d katısının düzlemsel yüzlerini ortografik olarak yansıtır. Kesitler modelle ilgili düzlemin kesişiminden `build123d.section` ile alınır. Düşey kesitlerde yatay ve düşey ölçek aynıdır. Renkler, aydınlatma ve gölgeler eğitim amaçlıdır. Piksel boyutundan ölçü alınmamalıdır. Sayısal kontroller [ölçüm raporundadır](VERIFY_R1.md).

Her dosya ayrı açılarak yön, kadraj, görünür kenarlar ve etiketler denetlendi. Tasarım incelemesindeki izometrik görünüş ile üç kesit aynen korundu. Ön, üst ve sağ görünüşler aynı kaynakla `sunum` modunda üretildi.
