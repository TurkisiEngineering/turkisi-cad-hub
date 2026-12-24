# Bölüm 6 · Render ve animasyon

1. [Türkişi CAD Agent v2 kaynak paketini](https://github.com/TurkisiEngineering/turkisi-cad-agent/archive/refs/tags/v2.zip) indir ve aç. İçinde `AGENTS.md` ile `blender/INDEX.md` bulunan klasörü Antigravity'de aç.
2. Bu dosyanın bulunduğu `bolum-06` klasörünü proje içindeki `out/` dizinine kopyala. Gerekirse `out` oluştur. Örneğin `out/bolum-06/01-p26/AJAN.txt` görünmeli.
3. Blender'ı kur. Yayında Blender 5.3.1 kullandık. [Stüdyo kurulumunu](https://github.com/TurkisiEngineering/turkisi-cad-agent/tree/v2/blender) incele. STEP dönüşümü için CadQuery, MP4 için FFmpeg gerekir.
4. Aşağıdaki uygulamalardan birini seç. O klasördeki `AJAN.txt` metnini yeni bir ajan oturumuna yapıştır. Önce düşük çözünürlükte dene. Her uygulama bağımsızdır.

| Klasör | İlk deneme |
|---|---|
| 01-p26 | Pirinç valfin yedi parçasını ayır ve yeniden birleştir. |
| 02-x4 | Dört kanadın faz farkını ışık izleriyle göster. |
| 03-burc | Hazır videodan bir makine filmi kurgula. |

İlk iki klasördeki `inspect/manifest.json` dosyaları örnek içe aktarma kayıtlarıdır. Kendi kurulumunda düğüm adlarını tekrar kontrol et. `.js.txt` ve `.part.txt` dosyaları başvuru metnidir.

[Canlı yayın](https://youtu.be/-t3a0bZuq2Y) · [Ders ve ek dosyalar](https://github.com/TurkisiEngineering/turkisi-cad-hub/tree/main/kurs/sifirdan-cad/bolum-06)
