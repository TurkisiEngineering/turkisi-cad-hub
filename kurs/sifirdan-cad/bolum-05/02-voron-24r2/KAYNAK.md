# Kaynak ve kullanım kayıtları

VORON Design ekibinin [Voron-2 projesi](https://github.com/VoronDesign/Voron-2), VORON 2.4r2 CoreXY. [Sabitlenen GitHub sürümü](https://github.com/VoronDesign/Voron-2/commit/7b32e405f0719881cca782500c822e01e3b16bf2) 7b32e405f0719881cca782500c822e01e3b16bf2. İndirme ve alt montajların hazırlanma tarihi 22 Aralık 2026.

- [Orijinal STEP arşivi, GitHub](https://github.com/VoronDesign/Voron-2/blob/7b32e405f0719881cca782500c822e01e3b16bf2/CAD/Voron_2.4r2_Assembly_STEP.zip) · [Yerel kopya](kaynak/Voron_2.4r2_Assembly_STEP.zip) · ZIP içindeki `Voron_2.4r2_Assembly.step` dosyasını `kaynak/Voron_2.4r2.step` adıyla çıkarın.
- [Kaynak CAD dizini](https://github.com/VoronDesign/Voron-2/tree/7b32e405f0719881cca782500c822e01e3b16bf2/CAD) · [Resmî Z aktarım ayarları](https://github.com/VoronDesign/Voron-2/blob/7b32e405f0719881cca782500c822e01e3b16bf2/firmware/klipper_configurations/SKR_1.4/Voron2_SKR_14_Config.cfg)
- [Proje lisansı GPL-3.0](https://github.com/VoronDesign/Voron-2/blob/7b32e405f0719881cca782500c822e01e3b16bf2/LICENSE) · [Özgün lisans metni](kaynak/LICENSE)

**Yayında kaynak satırı**
VORON 2.4r2 • VORON Design • github.com/VoronDesign/Voron-2 • GPL-3.0 • Alt montaj seçimi ve görselleştirme Türkişi Engineering

## Ne değişti?

Orijinal STEP dosyasından tek Z tahriki ve dört Z tahrikinin konumlandırılmış grubu seçildi. Türev STEP dosyaları GPL-3.0 kapsamında kaynakla birlikte sunulmuştur. `ayir.py` ilgili ürün ilişkilerini, dönüşümleri, renk referanslarını ve BREP kayıtlarını ayırır. Orijinal tahrik bileşenlerinin geometrisi korunmuştur. A modülü kendi yerel eksenlerinde, dört köşe grubu makine koordinatlarındadır.

`olc.py` OCP 8.0.1.1 ile bileşen ölçüleri ve geçerlilik kayıtlarını üretir. `hesap.py` ölçüleri ve kayış hesabını kontrol eder. `ag.py` tek modülün CAD yüzeylerini 260.702 üçgene ayırır. `ciz.py` Blender 5.3.1 Cycles ile iki eğitim görünüşü üretir. Vurgu renkleri sunum için seçildi. [Aktarma](Aktarma.png) görünüşünde muhafaza, ayak ve bazı bağlantılar gizli. [Modül](Modul.png) görünüşünde 51 katı birlikte gösterilir. İki görsel de kaynak modelin mevcut 16T sürümüdür.

## Dosya bütünlüğü

GitHub'ın ZIP ve lisans dosyaları, sabit sürümdeki dosya boyutlarına ve Git nesne kimliklerine karşı doğrulandı. İndirilen herhangi bir kod çalıştırılmadı. [STEP kayıt sayımları](kaynak/Sayim.json)

| Dosya | SHA-256 |
|---|---|
| Orijinal ZIP | `36c6c58e096aa89aa05a0ef22f3b49cbceedc950424332772461ab0c779cc1c6` |
| Tam STEP | `06b372e40217caa1a7d1f516cb74887247f809e41e1e389f740f290e98441b55` |
| Tek köşe STEP | `b837999cac44a58eebc1c5dbc48e6b9ddc061947ecd2682e3f97ad441faa9a6d` |
| Dört köşe STEP | `1cf379dfa28883d2a044cd768bb644e423c1bf20653ccada21d382a568fcd427` |
