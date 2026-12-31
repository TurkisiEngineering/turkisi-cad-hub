# ESP32 Feather V2 · Sökülebilir masaüstü kutusu

[**R2 paketini indir**](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/esp32-kutu/ESP32-Kutu-R2.zip) · [12 saniyelik montaj filmi](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/esp32-kutu/gorsel/patlatilmis-montaj.mp4) · [Bölüm 8](../) · [Yayını izle](https://youtu.be/q4vXVcB-g6w)

<p align="center">
  <a href="gorsel/patlatilmis-montaj.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="gorsel/render.png">
      <img src="gorsel/patlatilmis-montaj.webp" width="100%" alt="ESP32 kutusunun alttaki dört vidası ayrılıyor, kapak ile kart yükseliyor ve parçalar yeniden birleşiyor.">
    </picture>
  </a>
</p>

Bu iki parçalı kutu, Adafruit ESP32 Feather V2’yi kapağı açmadan USB-C üzerinden programlamak için tasarlandı. RESET ve SW38 düğmelerine ince bir plastik çubukla ulaşılabiliyor. Pil, dış kablo demeti ve lehimli pin sırası bu sürümün dışında.

## Dosyalar

| Amaç | Dosya |
|---|---|
| Kutu ölçülerini değiştirmek | [SolidCraft kutu modeli](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/esp32-kutu/esp32-kutu-r2.sc) |
| Kart yerleşimi ile çalışmak | [SolidCraft montajı](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/esp32-kutu/ESP32-Montaj.sc) |
| Başka bir CAD uygulamasına almak | [Kartlı STEP · AP242](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/esp32-kutu/ESP32-Kutu.step) |
| Baskı hazırlığı ve etkileşimli 3B gösterim | [İki STL, SolidCraft, STEP, çevrimdışı Montaj.html ve kılavuzlar](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-08/esp32-kutu/ESP32-Kutu-R2.zip) |

ZIP’i çıkarın. **Montaj.html** dosyasını WebGL 2 destekleyen bir tarayıcıda açıp **Ayır** düğmesine basın veya kaydırıcıyı sürükleyin. Filmde dört temsili vida eksenleri boyunca ayrılır. Dönme hareketi gösterilmez. STEP ve 3B gösterim, kaynak kartın 148 katısını ve iki plastik parçayı içerir.

## Kararları hangi ölçüler değiştirdi?

| Kart ve bağlantılar | İki tasarımın kesitleri |
|:---:|:---:|
| [![Kart üzerindeki bağlantılar ve destekler](gorsel/yerlesim.png)](gorsel/yerlesim.png) | [![Vida yatağı omzunun ilk ve ikinci kesiti](gorsel/revizyon.png)](gorsel/revizyon.png) |

USB-C tarafında iki Ø2,50 mm, anten tarafında iki Ø2,54 mm delik var. Dört halka ayak kartı alttan destekliyor. Kapaktaki kulelere alttan dört M2 × 8 mm naylon vida giriyor. İlk tasarımda ayakla tabanın birleşiminde yalnız 0,20 mm malzeme kaldı. İkinci sürümde dış boyutları koruyup bu kesiti dört ayakta da 1,60 mm’ye çıkardık.

| USB-C eksen kesiti | RESET ve SW38 |
|:---:|:---:|
| [![Kablo başı ve soket düzlemi](gorsel/usb-kesit.png)](gorsel/usb-kesit.png) | [![İki erişim çubuğu düğmelere değiyor](gorsel/dugmeler.png)](gorsel/dugmeler.png) |

Kutu **55,80 × 27,86 × 15,10 mm**. 12 × 7 mm kesitli, 16 mm uzunluğundaki örnek fiş gövdesine soket ağzına kadar her yanda 0,70 mm kaldı. USB’ye yakın delik RESET, diğeri SW38 için. Ø1,50 mm plastik çubuğun delikteki radyal payı 0,55 mm.

[110 ölçümün sonuçları](OLCUMLER.md) · [Kapalı kutu](gorsel/render.png) · [Patlatılmış görünüş](gorsel/patlatilmis.png) · [Vida kesiti](gorsel/baglanti.png) · [Boşluklar](gorsel/bosluklar.png)

## İlk prototip

PETG ve 0,40 mm nozul hedeflendi. Alt gövde düz tabanına, kapak dış üst yüzüne yatırılır. Kör ön delikler Ø1,60 mm. Baskıdan sonra kontrol edip M2 × 0,4 dip kılavuzuyla diş açın. Dört naylon vidanın başı Ø4 × 1,30 mm seçildi. Kabloyu çıkarıp vidaları sökün, kapağı ve kartı sırayla kaldırın.

**CAD denetimi** sırasında ikinci sürümün 110 ölçümü geçti. Kartlı STEP yeniden açıldığında 150 kapalı katı bulundu. Plastiklerin birbirleriyle ve kartla oluşturduğu 297 çiftte istenmeyen kesişim hacmi sıfırdı. Özgün kartın kendi içindeki yedi küçük kesişim ile hacmi çözülemeyen iki LED teması ayrı tutuldu.

**Fiziksel denemeler bekliyor.** B ayağı ile yanındaki küçük PCB deliğinin kenarı arasında modelde yalnızca 0,009 mm var. Kartı önce vidasız oturtun ve ayakların lehime basmadığını kontrol edin. Kapaktaki 0,25 mm geçme payını, vidaların tutuşunu ve gerçek kabloyu deneyin. Programlama, düğme hareketi, sıcaklık ve kablosuz bağlantı numunede sınanmalı.

[Adafruit kaynak kartı](../ESP32-Feather-V2.step) · [Adafruit MIT lisansı](../Adafruit-MIT.txt) · [Tasarım gereksinimleri](../AJAN.txt)
