# Bölüm 6 · Yapay zekâ ile render ve animasyon

**Sıfırdan Yapay Zekâ ile CAD** · 24 Aralık 2026 Perşembe · 21.00 TRT · [Yayını izle](https://youtu.be/-t3a0bZuq2Y) · [Kurs sayfası](../README.md)

**[Üç uygulamanın promptlarını ve girdilerini birlikte indir (ZIP)](https://raw.githubusercontent.com/TurkisiEngineering/turkisi-cad-hub/main/kurs/sifirdan-cad/bolum-06/Canli-Girdiler.zip)**

Arşivdeki `bolum-06` klasörünü [Türkişi CAD Agent v2](https://github.com/TurkisiEngineering/turkisi-cad-agent/archive/refs/tags/v2.zip) içindeki `out/` klasörüne kopyala. Antigravity'de `AGENTS.md` ile `blender/` bulunan proje kökünü aç. Aşağıdan bir prompt seçip Neon'a yapıştır. [Adım adım kurulum](BASLA.md)

| [01 · P26 iğne valf](01-p26/) | [02 · Dragonfly X4](02-x4/) | [03 · Burç montaj makinesi](03-burc/) |
|:---:|:---:|:---:|
| [![Pirinç valf](../../../yayinlar/2026-12-22-p26-igne-valf/gorunus.png)](01-p26/AJAN.txt) | [![Dört kanatlı mikro robot](../../../yayinlar/2026-12-22-opus-56-cad/dragonfly-x4/gorsel/dragonfly-x4-onizleme.png)](02-x4/AJAN.txt) | [![Muhafazalı burç montaj makinesi](03-burc/urun.png)](03-burc/AJAN.txt) |
| [Promptu kopyala](01-p26/AJAN.txt) | [Promptu kopyala](02-x4/AJAN.txt) | [Promptu kopyala](03-burc/AJAN.txt) |
| [Montaj STEP](01-p26/P26-igne-valf-montaji.step) · [Malzeme ve hareket](01-p26/NOTLAR.md) | [GLB](02-x4/dragonfly_x4_montaj.glb) · [Hareket CSV](02-x4/hareket_361_si.csv) · [Parametreler](02-x4/dragonfly_x4_parametreler.json) | [SolidCraft r6](03-burc/burc-r6.sc) · [Hareket CSV](03-burc/hareket.csv) · [Çevrim MP4](03-burc/cevrim.mp4) |

**[Burç makinesinin hareketli Blender sahnesi ve 121 orijinal PNG karesi](03-burc/ekler/)** · Kamera veya ışık değiştireceksen sahneyi indir. İlk kurgu için küçük paketteki video yeterli.

## Claude ile yapılan sonuçlar

| P26 iğne valf | Dragonfly X4 | Burç montaj makinesi |
|:---:|:---:|:---:|
| [![Patlatılmış iğne valf](cekimler/onizleme/p26.jpg)](cekimler/01-p26/p26_film.mp4) | [![Kanat uçlarının ışık izleri](cekimler/onizleme/x4.jpg)](cekimler/02-x4/x4_film.mp4) | [![Çalışan burç montaj makinesi](cekimler/onizleme/burc.jpg)](cekimler/03-burc/burc_film.mp4) |

Aynı üç prompt Claude Code (Opus 5.6) ve Blender 5.2.6 ile çalıştırıldı. [Filmler, PNG'ler, Blender sahneleri ve betikler](cekimler/)

## Yayında ne yapıyoruz?

1. **Yedi parça, tek imza.** Set vidasının içinden başlayıp parçaları havada ayırıyoruz. Topuz, mil ve set vidası birlikte dönüyor. [P26](../../../yayinlar/2026-12-22-p26-igne-valf/) bir şekil modelidir. Akış veya sızdırmazlık gösterilmez.
2. **Dört kanadın ışık izi.** Arka kanatlar ön kanatlardan 90° önde. Gerçek uç konumlarını kullanarak renkli izler çiziyoruz. [Dragonfly X4](../../../yayinlar/2026-12-22-opus-56-cad/dragonfly-x4/) için CSV ile eşleşen doğrusal aktüatörlü GLB'yi kullan. Kranklı STEP farklı bir montajdır.
3. **Tek motor, altı istasyon.** [Ürün çekimini](03-burc/urun.png), [patlatılmış görünüşü](03-burc/patlatma.png) ve 121 karelik videoyu Blender'da birleştiriyoruz. [Kare rehberi](03-burc/NOTLAR.md) ile robotun parçayı bıraktığı ve presin indiği anlara bak. [Orijinal proje ve STEP](../../../yayinlar/2026-12-22-opus-56-cad/otomasyon/)

Tek dosya için GitHub'da **Download raw file** seçeneğini kullan. [Dosya özetleri](SHA256.txt) · [Blender stüdyo kılavuzu](https://github.com/TurkisiEngineering/turkisi-cad-agent/tree/v2/blender)
