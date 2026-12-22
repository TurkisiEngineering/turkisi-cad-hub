# Bölüm 5 · STEP dosyalarını yapay zekâ ile düzenlemek

**Sıfırdan Yapay Zekâ ile CAD** · 22 Aralık 2026 · [Yayını izle](https://youtu.be/gCrjrS_0xnM) · [Kurs sayfası](../README.md)

**[Üç projenin başlangıç dosyalarını birlikte indir (ZIP)](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-05/Canli-Girdiler.zip)**

Arşivi açıp istediğin klasördeki `AJAN.txt` ile başla. Pakette altı STEP girdisi var. Tam yazıcı, tam robot ve karşılaştırma modelleri için aşağıdaki proje klasörlerini kullan.

| [01 · CAD kumandası](01-cad-kumandasi/) | [02 · VORON 2.4r2](02-voron-24r2/) | [03 · Marvin Bot Max](03-marvin-bot-max/) |
|:---:|:---:|:---:|
| [![Üç tuş ve kadran](01-cad-kumandasi/ornek-cozum/sonuc.png)](01-cad-kumandasi/) | [![Kasnak ve kayış](02-voron-24r2/Aktarma.png)](02-voron-24r2/) | [![İnsansı robot](03-marvin-bot-max/Marvin-Max.png)](03-marvin-bot-max/) |
| [Kart, anahtar ve enkoder](01-cad-kumandasi/kaynak/) | [Tek köşe](02-voron-24r2/01-Z-Drive-A.step) · [Dört köşe](02-voron-24r2/02-Z-Drive-4.step) | [İki ayak](03-marvin-bot-max/Ayaklar.step) |
| [Referans yerleşimi](01-cad-kumandasi/referans.step) · [Örnek çözüm](01-cad-kumandasi/ornek-cozum/kumanda.step) | [Tam yazıcı (ZIP)](02-voron-24r2/kaynak/Voron_2.4r2_Assembly_STEP.zip) | [Tam robot (ZIP)](03-marvin-bot-max/marvin_bot_max.step.zip) · [63 modül ve parça (ZIP)](03-marvin-bot-max/marvin-moduller.zip) |

## Isınma · Rulman flanşı

[Başlangıç modelini](flans-girdi.step) aç. Eksen deliğini Ø26 mm’den Ø36 mm’ye genişlet. Dört Ø8 mm deliği, merkezleri değişmeden X yönünde 18 × 8 mm yuvaya dönüştür. [Örnek sonuçla](flans-sonuc.step) karşılaştır.

## Sonucu nasıl kontrol ederim?

1. Kaynağın bir kopyasında çalış. Birimi, bileşen sayısını ve sabit kalacak eksenleri kaydet.
2. Düzenlediğin STEP dosyasını yeniden aç. Değişen ölçüleri, katı sayısını ve olası çakışmaları karşılaştır.
3. Hareketi veya sökme yolunu ölçüm ve kesitlerle göster. [CAD Hub’da sonucu paylaş](https://github.com/TurkisiEngineering/turkisi-cad-hub/discussions).

Tek bir dosyayı indirmek için GitHub’da dosyayı açıp **Download raw file** seçeneğini kullan. Özgün kaynaklar ve lisanslar proje klasörlerinde yer alıyor.

[STEP dosya listesi ve SHA-256 özetleri](STEP-SHA256.txt) · [Türkişi CAD Agent](https://github.com/TurkisiEngineering/turkisi-cad-agent)
