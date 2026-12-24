# Burç montaj makinesi · Blender sahnesi ve 121 kare

[Küçük yayın paketindeki](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-06/Canli-Girdiler.zip) MP4 ilk kurgu için yeterlidir. Bu ekler, kamera ve ışığı değiştirmek veya orijinal PNG dizisiyle çalışmak isteyenler içindir.

## Hareketli Blender sahnesi

[1. parça · 84 MiB](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-06/03-burc/ekler/burc-r6.zip.001) · [2. parça · 84 MiB](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-06/03-burc/ekler/burc-r6.zip.002) · [3. parça · 76 MiB](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-06/03-burc/ekler/burc-r6.zip.003)

1. Üç parçayı da aynı klasöre indir. Dosya adlarını ve sonlarındaki numaraları koru.
2. [7-Zip](https://www.7-zip.org/) ile yalnızca `burc-r6.zip.001` dosyasını seçip **Buraya çıkar** komutunu kullan. Eğer önce tek bir `burc-r6.zip` oluşursa onu da aç.
3. `burc-r6.blend` dosyasını proje içindeki `out/bolum-06/03-burc/` klasörüne koy. Blender 5.3.1'de açıp 1, 41, 56, 85 ve 121. kareleri incele. Yeni render için farklı bir çıktı klasörü seç.

macOS veya Linux'ta üç parçayı indirdiğin klasörde şu komutlarla açabilirsin.

```sh
cat burc-r6.zip.001 burc-r6.zip.002 burc-r6.zip.003 > burc-r6.zip
unzip -n burc-r6.zip
```

Çıkan Blender dosyasının SHA-256 özeti `7109a7dddac222febb24b9e47e4dc846323d2940f26f9bff179395164a967e67`.

## Orijinal PNG dizisi

[0001–0060 · 86 MiB](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-06/03-burc/ekler/kareler-0001-0060.zip) · [0061–0121 · 86 MiB](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-06/03-burc/ekler/kareler-0061-0121.zip)

Bunlar iki bağımsız ZIP dosyasıdır. İkisini de doğrudan `out/bolum-06/03-burc/` içine çıkar. İki arşivin içindeki `frames` klasörlerini birleştir. İlk görüntü `frames/0001.png`, son görüntü `frames/0121.png` olmalı. Dizi 1344 × 1080 piksel ve 24 kare/sn hızındadır.

[Beş indirmenin SHA-256 özetleri](SHA256.txt) · [Kare rehberi](../NOTLAR.md) · [Bölüm 6](../../README.md)
