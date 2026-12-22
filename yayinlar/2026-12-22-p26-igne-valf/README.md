# P26 · İğne valf

[← Yayın dosyaları](../README.md) · [Aynı yayının projeleri](../2026-12-22-opus-56-cad/) · [20 saniyelik montaj ve kesit animasyonu](P26-Igne-Valf.mp4) · [Canlı yayın](https://www.youtube.com/watch?v=BYmoY9qsriU) · [Şartname](https://github.com/TurkisiEngineering/turkisi-cad/blob/main/benchmark/specs/P26-igne-valf/spec.md) · [Yapım notları](NOTLAR.md)

22 Aralık 2026 canlı yayınında, yalnız yazılı şartnameden kuruldu. Claude Opus 5.6, modeli claude.ai içindeki 3D Builds'te hazırladı. Görsel ya da teknik resim verilmedi.

| Model | Eksenden kesit (z = 0) |
|---|---|
| ![İğne valf, 3D Builds modeli](gorunus.png) | ![İğne valfin eksenden kesiti](kesit.png) |

| | |
|---|---|
| Gövde sayısı | 7 |
| Ölçülen toplam hacim | 24 048,99 mm³ |
| Şartname | 24 049,65 mm³ |
| Fark | −%0,003 |
| Gövde başına en büyük hacim farkı | +%0,044 (salmastra somunu; sınır %0,5) |
| Süre | modelleme ve ilk denetim yaklaşık 14 dakika |

Hacimler, teslim STEP dosyaları OpenCascade ile açılıp ince ağ üzerinden ölçüldü.

> [!WARNING]
> **Bu çalışan bir valf değil, şekil modelidir.** Kaynak modelde olduğu gibi portlar kör; akış yolu, yuva, iğne ucu ve salmastra yok. Bu dosyalardan üretilen bir parçayı basınca bağlamayın. Üretimden önce tasarımı yetkin birine kontrol ettirin.

## Dosyalar

| Gövde | STEP | Kaynak |
|---|---|---|
| Montaj, 7 gövde | [P26-igne-valf-montaji](step/P26-igne-valf-montaji.step) | [main.asm](kaynak/main.asm.txt) |
| P01 Valf gövdesi | [P01-valf-govdesi](step/P01-valf-govdesi.step) | [valve_body](kaynak/valve_body.part.txt), [port_tap](kaynak/port_tap.part.txt) |
| P02 Kovan | [P02-kovan](step/P02-kovan.step) | [bonnet_sleeve](kaynak/bonnet_sleeve.part.txt) |
| P03 Salmastra somunu | [P03-salmastra-somunu](step/P03-salmastra-somunu.step) | [gland_nut](kaynak/gland_nut.part.txt) |
| P04 Mil | [P04-mil](step/P04-mil.step) | [stem](kaynak/stem.part.txt) |
| P05 Topuz | [P05-topuz](step/P05-topuz.step) | [knob](kaynak/knob.part.txt), [knob_cavity](kaynak/knob_cavity.part.txt) |
| H1 Panel somunu | [H1-panel-somunu](step/H1-panel-somunu.step) | [panel_nut](kaynak/panel_nut.part.txt) |
| H2 Set vidası | [H2-set-vidasi](step/H2-set-vidasi.step) | [set_screw](kaynak/set_screw.part.txt) |

STEP dosyaları mm birimindedir ve bütün gövdeler şartnamenin global çerçevesindedir (valf ekseni Y). `kaynak/` klasöründe 3D Builds'in metin tabanlı CAD dosyaları (Partdown) ile deneme ve montaj sekmeleri var.

Montajdaki dosya adlarıyla eşleştirmek için kaynakların bir kopyasında yalnızca sondaki `.txt` uzantısını kaldırın. Örneğin `main.asm.txt` dosyası `main.asm`, `stem.part.txt` dosyası `stem.part` olur. Montajın kullandığı parçaları aynı klasörde tutun.

## STEP dosyalarının yeniden kontrolü

FreeCAD 26.3 ile montajı ve yedi parça dosyasını ayrı ayrı açtık. Montajda yedi geçerli katı var. Her katının hacmi ve ağırlık merkezi kendi STEP dosyasındaki değerlerle eşleşti. Y eksenindeki toplam yükseklik 77,216 mm. Şartnamenin koruduğu mil ve gövde kesişimi 107,73 mm³.

FreeCAD montaj hacmini 24 049,57 mm³ hesapladı. Üst tablodaki 24 048,99 mm³ değeri ince ağ hesabından geliyor. İki yöntemin farkı 0,58 mm³. [Ölçüm notları](NOTLAR.md#ölçerken-dikkat) helisel yüzeylerin hesaba etkisini açıklıyor.

## Bilmeniz gerekenler

- **Bu bir lig puanı değil.** Model şartnamenin kabul tablosuyla karşılaştırıldı, ligin değerlendirme kodu çalıştırılmadı.
- **P26'nın hedef listeleri herkese açık.** Model yalnız şartnameden kuruldu; hedef klasöründen sadece `spec_dogrulama.md`, o da kurulum bittikten sonra okundu. Yine de ligin uyarısı geçerli: P01–P45 artık kör sınav değil.
- **Şartnamede bir çelişki var** (T4 panel dişinin konumu). Ayrıntı: [NOTLAR](NOTLAR.md#kararlar).
