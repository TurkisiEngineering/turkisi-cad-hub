# Tek motorlu burç montaj makinesi · r6

Bir ana mil altı istasyona hareket verir. İlk karede tutucu yeni iş parçasını taşır. Son karede tabla başlangıca göre bir istasyon ileridedir. Farklı istasyonlarda aynı anda farklı parçalar işlenir.

| Kare | Ana mil | Görüntüdeki olay |
|---:|---:|---|
| 1 | 0° | Çevrim başlar. |
| 41 | 120° | Tabla 60° ilerlemiştir. |
| 56 | 165° | Robot parçayı yuvaya bırakmıştır. |
| 85 | 252° | Pres koçu başlangıca göre 35 mm aşağıdadır. |
| 89 | 264° | Tahliye edilen parça oluktadır. |
| 115 | 342° | Robot yeni parçayı almıştır. |
| 121 | 360° | Ana mil ilk yönüne döner. Tabla ileride kalır. |

Numaralar 1'den başlar. Videoda n'inci karenin zamanı (n − 1) / 24 saniyedir. Tasarımda bir çevrim 2 saniye sürer. Gösterimde ilk kareden son kareye 5 saniye geçer. Çevrim videosunda mekanizmayı göstermek için muhafaza gizlendi.

- `hareket.csv` noktalı virgülle ayrılmıştır. Ondalık işareti virgüldür. Zamanlar saniye, açılar derece, doğrusal yer değiştirmeler mm cinsindendir. Presin aşağı yönü pozitiftir.
- `burc-r6.sc` özgün SolidCraft montajıdır. Blender kurgusu için `cevrim.mp4` ve iki PNG yeterlidir.
- `urun.png` muhafazalı görünüşü, `patlatma.png` kayıtlı montaj ayırma yönlerini gösterir. Kaynak çekimleri Blender 5.3.1 ile üretildi.
- Bu çalışma bir kinematik sunumdur. Kanal ve oluktaki parçalar tek ara konumla gösterilir. Fiziksel temas, güvenlik ve imalat uygunluğu bu filmle doğrulanamaz.

[Kaynak model, hareket tarifleri ve STEP dosyası](https://github.com/TurkisiEngineering/turkisi-cad-hub/tree/main/yayinlar/2026-12-22-opus-56-cad/otomasyon)
