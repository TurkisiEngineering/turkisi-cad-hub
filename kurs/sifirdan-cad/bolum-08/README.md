# Bölüm 8 · ESP32 kutusu tasarlıyoruz

**Sıfırdan Yapay Zekâ ile CAD** · 31 Aralık 2026 Perşembe · 21.00 TSİ · [Yayını izle](https://youtu.be/q4vXVcB-g6w) · [Kurs takvimi](../README.md#takvim)

## Yayında hazırlanan kutu

<p align="center">
  <a href="esp32-kutu/">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="esp32-kutu/gorsel/render.png">
      <img src="esp32-kutu/gorsel/patlatilmis-montaj.webp" width="100%" alt="ESP32 kutusunun alttaki dört vidası ayrılıyor, kapak ile kart yükseliyor ve parçalar yeniden birleşiyor.">
    </picture>
  </a>
</p>

**[SolidCraft projesi ve kontrol sonuçları](esp32-kutu/)** · [Baskı ve CAD paketi](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/esp32-kutu/ESP32-Kutu-R2.zip) · [Sökme ve montaj filmi](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/esp32-kutu/gorsel/patlatilmis-montaj.mp4)

## Aynı görevin SolidWorks çözümü

[![SolidWorks ile tasarlanan ESP32 kutusunun patlatılmış görünüşü](solidworks-cozumu/gorsel/patlatilmis.png)](solidworks-cozumu/)

**[SolidWorks çözümü ve kontrol sonuçları](solidworks-cozumu/)** · 55,8 × 27,86 × 14,6 mm, iki vida ve plastik kancayla kapanan kapak. [Düzenlenebilir model](solidworks-cozumu/solidworks/)

## Aynı kartla başlayın

**[Prompt ve kart modelini birlikte indir (ZIP)](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/Canli-Girdiler.zip)** &nbsp; · &nbsp; [Promptu kopyala](AJAN.txt) &nbsp; · &nbsp; [STEP’i indir](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/ESP32-Feather-V2.step)

[![Adafruit ESP32 Feather V2 kartının STEP modelinden alınmış görünüşü](ESP32-Feather-V2.png)](ESP32-Feather-V2.png)

**USB-C kablosu kutuya tam oturacak mı?** Kartı ölçerek başlayacağız. Alt gövdeyi ve sökülebilir kapağı tasarlayıp fişin giriş yolunu, RESET ve SW38 düğmelerine erişimi ve kartın nasıl söküleceğini kontrol edeceğiz.

## Yayına katıl

1. ZIP’i aç. [Türkişi CAD Agent](https://github.com/TurkisiEngineering/turkisi-cad-agent) kullanıyorsan içindeki `bolum-08` klasörünü projenin `out/` dizinine kopyala. STEP yolu `out/bolum-08/ESP32-Feather-V2.step` olacak.
2. Proje kökünde kullandığın CAD programını belirt. Örneğin “SolidCraft ile çalış” yazıp [AJAN.txt](AJAN.txt) metnini aynı mesaja yapıştır. Ayrı bir ortamda çalışıyorsan STEP dosyasını mesaja ekle.
3. Ajanın ilk ölçümlerini aşağıdaki tabloyla karşılaştır. Kutuyu yayında birlikte oluşturacağız. Pakette başlangıç kartı, tasarım promptu ve kartın lisansı var.

## İlk ölçüleri kontrol et

[Adafruit ESP32 Feather V2, ürün 5400](https://www.adafruit.com/product/5400) için üreticinin [STEP modelini](ESP32-Feather-V2.step) FreeCAD 26.3 ile açtık. 148 katının tamamı kapalı ve geçerli. Aşağıdaki değerler bu dosyadan ölçüldü. Koordinatlar milimetre cinsinden ve PCB’nin alt yüzeyi Z = 0 düzleminde.

| Kontrol | Modeldeki değer |
|---|---|
| Çıplak PCB | 50,80 × 22,86 × 1,57 mm |
| Bileşenler dahil dış ölçüler | 51,895 × 22,86 × 6,37 mm |
| USB-C giriş yüzü | −X yönünde, PCB kenarından 1,095 mm dışarıda |
| USB-C tarafındaki delikler | X = 2,54 ve Y = 2,54 / 20,32 · Ø2,50 mm |
| Karşı uçtaki delikler | X = 48,26 ve Y = 2,54 / 20,32 · Ø2,54 mm |

**Baskıdan önce** kendi kartının sürümünü ve kablonun plastik başlığını ölç. Prompttaki fiş boyutları ve baskı boşlukları ilk deneme için seçildi. Başka bir ESP32 kartı kullanıyorsan delik, düğme ve konektör konumlarını o karttan yeniden al.

[Adafruit’in kaynak STEP dosyası](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/5400%20ESP32%20Feather%20V2/5400%20ESP32%20Feather%20V2.step) · [Kart üzerindeki bağlantılar ve düğmeler](https://learn.adafruit.com/adafruit-esp32-feather-v2/pinouts) · [MIT lisansı](Adafruit-MIT.txt)

STEP dosyasının yalnızca adı kısaltıldı. Görsel bu modelden üretildi. Renkler, anten izi ve delik çevresindeki metal kaplama temsili. STEP SHA-256 özeti `03d772cce4cf21e474096da40b22c31896babd4643d98557aa730d3fff8074cc`.
