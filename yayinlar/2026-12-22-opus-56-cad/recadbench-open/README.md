# ReCADBench Open · Taramadan CAD’e

[← Yayının tüm projeleri](../README.md) · [22 Aralık 2026 canlı yayını](https://www.youtube.com/watch?v=BYmoY9qsriU) · [100 saniyelik tarama ve model karşılaştırması](recadbench-opus56.mp4) · [Gönderim ZIP’i](submission.zip) · [ReCADBench Open](https://huggingface.co/spaces/mikbalarikan/recadbench-open)

Claude Opus 5.6, turkisi-cad-agent ve SolidCraft ile bir diyaframlı pompadan ve bir espresso makinesinden alınan on taramayı parametrik parçalara dönüştürdü. Her görselde solda ham taramadan örneklenmiş noktalar, sağda aynı açıdan STEP modeli var.

| Motor yuvası | Üç yollu valf |
|---|---|
| ![Motor yuvası taraması ve katı modeli](motor-yuvasi.jpg) | ![Üç yollu valf taraması ve katı modeli](uc-yollu-valf.jpg) |

**On STEP dosyası da tek katı ve kaba boyut kontrollerini geçti.** Bağımsız incelemede dokuz model onaylandı. **Termoblok için revizyon istendi.** Arşivde, gönderim ZIP’indeki üçüncü sürüm korunuyor. Termostat pedinin uçlarındaki oluklar fazla geniş. Yarık ve lob ağızlarındaki yuvarlatmalar eksik.

## Parçalar ve yerel ölçümler

Her parçada taramadan örneklenen 50.000 noktanın CAD yüzeyine uzaklığı ölçüldü. P95, örneklerin %95’inin altında kaldığı sapmayı gösterir. Resmî benchmark puanı bu arşivde yer almıyor.

| No | Parça | Dosyalar | Medyan (mm) | P95 (mm) | İnceleme |
|---:|---|---|---:|---:|---|
| 01 | Motor yuvası | [STEP](r385_hs01_motor_mount/output.step) · [SolidCraft](r385_hs01_motor_mount/model.sc) | 0,040 | 0,186 | Onaylandı |
| 02 | Salınım plakası | [STEP](r385_dr02_wobble_plate/output.step) · [SolidCraft](r385_dr02_wobble_plate/model.sc) | 0,042 | 0,188 | Onaylandı |
| 03 | Pompa kafası | [STEP](r385_hs04_pump_head/output.step) · [SolidCraft](r385_hs04_pump_head/model.sc) | 0,062 | 0,341 | Onaylandı |
| 04 | Diyafram çerçevesi | [STEP](r385_hs02_diaphragm_frame/output.step) · [SolidCraft](r385_hs02_diaphragm_frame/model.sc) | 0,080 | 0,371 | Onaylandı |
| 05 | Eksantrik göbek | [STEP](r385_dr01_eccentric_hub/output.step) · [SolidCraft](r385_dr01_eccentric_hub/model.sc) | 0,040 | 0,174 | Onaylandı |
| 06 | Conta taşıyıcısı | [STEP](od_g04_brewing_gasket_support/output.step) · [SolidCraft](od_g04_brewing_gasket_support/model.sc) | 0,041 | 0,154 | Onaylandı |
| 07 | Buhar düğmesi | [STEP](od_s03_steam_knob/output.step) · [SolidCraft](od_s03_steam_knob/model.sc) | 0,052 | 0,275 | Onaylandı |
| 08 | Üç yollu valf | [STEP](od_h22_three_way_valve/output.step) · [SolidCraft](od_h22_three_way_valve/model.sc) | 0,045 | 0,196 | Onaylandı |
| 09 | Debimetre | [STEP](od_h24_flowmeter/output.step) · [SolidCraft](od_h24_flowmeter/model.sc) | 0,060 | 0,285 | Onaylandı |
| 10 | Termoblok | [STEP](od_h11_thermoblock/output.step) · [SolidCraft](od_h11_thermoblock/model.sc) | 0,044 | 0,345 | **Revizyon istendi** |

Taramanın erişemediği yüzeylerde varsayımlar var. Üç yollu valfin iç kanal ölçüleri tahmin edildi. Debimetrenin iç haznesi görülemediği için gövde dolu modellendi.

## Dosyaları kullanma

- STEP dosyalarında birim milimetredir. Parçalar tarayıcının koordinat sistemindedir.
- SolidCraft kopyalarından ham tarama referansı ile önbellek çıkarıldı. Parametreler ve modelleme geçmişi korundu. Yerel kopyalar SolidCraft’ta yeniden açılarak STEP karşılıklarıyla kontrol edildi.
- [submission.zip](submission.zip) kökünde `meta.json` ve her görev klasöründe `output.step` bulunur. Düzenlenebilir kaynaklar ZIP’in dışında tutuldu.

## Kaynak

[ReCADBench, 2026, sürüm 0.3.0](https://github.com/mikbalarikan/ReCADBench) · [mikbalarikan/recadbench-inputs taramaları](https://huggingface.co/datasets/mikbalarikan/recadbench-inputs) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Taramalar bu çalışma için yeniden modellendi ve karşılaştırma görsellerinde nokta bulutuna dönüştürüldü.
