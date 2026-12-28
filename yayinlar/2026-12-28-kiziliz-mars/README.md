# KIZILİZ R2.1 · Otonom Mars keşif aracı

**Türkişi Engineering** · 28 Aralık 2026

<p align="center">
  <a href="https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/medya/KIZILIZ_Inis.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="medya/Inis.jpg">
      <img src="medya/KIZILIZ_Inis.gif" width="600" alt="Sky Crane alçalıyor, KIZILİZ üç halatla yere iniyor. Taşıyıcı ayrılıyor ve kamera direği yükseliyor.">
    </picture>
  </a>
</p>

**Son yedi metre nasıl geçiliyor?** Taşıyıcı havada kalırken üç askı hattı açılıyor. Altı tekerlek yere oturunca hatlar serbest kalıyor. Taşıyıcı uzaklaştıktan sonra kamera direği açılıyor. Bu 10 saniyelik hızlandırılmış 3B canlandırma, [iniş hesabındaki](sim/descent.json) konumları kullanıyor.

[İniş GIF’ini indir](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/medya/KIZILIZ_Inis.gif) · [1440 × 1080 MP4](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/medya/KIZILIZ_Inis.mp4) · [Kamera ve hareket kodu](src/inis.py)

## Patlatılmış montaj

<a href="https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/medya/KIZILIZ_3B.mp4">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="kontrol/Kimlik.jpg">
    <img src="medya/KIZILIZ.gif" alt="KIZILİZ yüzey aracının patlatılmış montajı" width="100%">
  </picture>
</a>

[Montaj GIF’i](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/medya/KIZILIZ.gif) · [Yüksek çözünürlüklü MP4](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/medya/KIZILIZ_3B.mp4) · [Mars yüzeyinden bir kare](kontrol/son.jpg)

[**CAD ve 3B inceleyiciyi indir** · 52 MB](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/KIZILIZ_R21_CAD.zip) · [**Görev filmini indir** · 1 dk 44 sn](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/film/KIZILIZ.mp4) · [**Teknik resimler** · PDF](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/drawings/KIZILIZ_Teknik.pdf)

Sekiz motorlu Sky Crane, aracı üç askı hattıyla yüzeye indirir. KIZILİZ, altı petek tekerlek üzerinde ilerlerken hareketli direğiyle araziyi tarar. Beş eksenli kol numune alır. Şasinin altında taşınan mini hava aracı, araç uzaklaştıktan sonra keşfe çıkar.

## Modeli açın

Hızlı paketi çıkarın ve `app/index.html` dosyasını WebGL destekli bir tarayıcıda açın. Bir parçaya tıklayarak malzemesini ve montaj sırasını görebilirsiniz. Paket ayrıca CAD dosyalarını, parametrik kaynakları ve simülasyon verilerini içerir.

SolidCraft'ta [ana montajı](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/KIZILIZ.sc) açın. İniş kademesi ayrılana kadar direği katlı tutun. Diğer CAD yazılımları için [tam montajı](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/KIZILIZ.step) veya [yüzey konumunu](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/KIZILIZ_Yuzey.step) STEP olarak indirin.

| Alt montaj | SolidCraft | STEP |
|---|---|---|
| Şasi ve gövde | [body.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/body.sc) | [body.step](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/body.step) |
| Rocker-bogie süspansiyon | [mobility.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/mobility.sc) | [mobility.step](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/mobility.step) |
| Petek tekerlekler | [wheels.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/wheels.sc) | [wheels.step](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/wheels.step) |
| Kamera ve lazer direği | [mast.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/mast.sc) | [mast.step](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/mast.step) |
| Beş eksenli robot kol | [arm.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/arm.sc) | [arm.step](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/arm.step) |
| Mini hava aracı | [drone.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/drone.sc) | [drone.step](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/drone.step) |
| Sky Crane | [sky.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/sky.sc) | [sky.step](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/cad/systems/sky.step) |

## Tüm projeyi indirin

Filmler, görseller, raporlar ve doğrulama kayıtları dahil yalnızca bu yayını almak için Git ile aşağıdaki komutları çalıştırın.

```sh
git clone --filter=blob:none --sparse https://github.com/TurkisiEngineering/turkisi-cad-hub.git
cd turkisi-cad-hub
git sparse-checkout set yayinlar/2026-12-28-kiziliz-mars
cd yayinlar/2026-12-28-kiziliz-mars
```

İndirdiğiniz klasörde `KIZILIZ.html` dosyasını açın. `MONTAJ.html` alt sistemleri ve kesitleri, `IZLE.html` araştırma ve tasarım çalışmalarını gösterir. Yerel sayfalar ve 3B uygulama çevrimdışı çalışır.

| İnceleme | Dosyalar |
|---|---|
| Tasarımı değiştirme | [Kurulum ve üretim kılavuzu](OKU.md) · [Kaynak kodu](src/) · [Bağımlılıklar](requirements.txt) |
| İmalat verileri | [498 parça STEP](cad/parts/) · [Malzeme listesi](cad/BOM.csv) · [A3 ve DXF paftaları](cad/drawings/) |
| Hareket | [Çalışma prensipleri](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/film/Mekanizmalar.mp4) · [Patlatılmış montaj](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-28-kiziliz-mars/film/Patlatilmis.mp4) · [16 ayrı video](film/bolumler/) |
| Araştırma ve hesaplar | [Araştırma notları](arastirma/) · [Mühendislik raporları](rapor/) · [Simülasyon verileri](sim/) |
| Kontrol | [Ölçüm kayıtları](kontrol/) · [SHA-256 listesi](SHA256.txt) · [Ürün görselleri](gorsel/) |

## Animasyonu yeniden üretin

[Kurulum kılavuzundaki](OKU.md) Python ortamında, bu klasörden çalıştırın. İlk komut CAD geometrisinden 240 kare üretir. İkincisi başlık ve sürüm bilgisini ekleyip sekiz saniyelik döngüyü MP4 ve GIF olarak kaydeder. Son komut dikey kurgu için 22,5 saniyelik temiz görüntü oluşturur. Animasyon kaynakları bu depodaki [src](src/) klasöründedir. Hızlı ZIP, R2.1'in özgün CAD ve simülasyon kaynaklarını içerir.

```sh
python src/orbit.py Orbit.mp4
python src/promo.py Orbit.mp4 medya
python src/social_shots.py Orbit.mp4 Sahne.mp4
```

İniş sekansını yeniden üretmek için aynı ortamda aşağıdaki komutu çalıştırın. Betik R2.1 geometrisini ve konum kayıtlarını altı kamera planıyla yeniden işler. Windows yazı tiplerini ve OpenGL bağlamını kullanır. İsteğe bağlı olarak PATH üzerinde Gifsicle varsa GIF’i web için sıkıştırır.

~~~sh
python src/inis.py
~~~

## Tasarımın sınırları

Bu bir mühendislik ön tasarımıdır. Ana montajda 1.342 katı, 49 montaj bağlantısı ve 19 hareket ilişkisi bulunur. Mini hava aracının 2,496 kg kütle tahmini güç ve enerji sınırlarını aşıyor. Filmdeki uçuş, deneyle doğrulanması gereken 2,242 kg seçeneğini gösterir. [Tasarım kararları ve açık testler](rapor/karar.md) bu farkı açıklıyor.

GitHub kopyasında iki uzun film dosya boyutu için yeniden kodlandı. Çözünürlük 1600 × 900, kare hızı 24 kare/sn ve her filmin süresi 104 saniyedir. Ana filmde özgün ses ve 14 bölüm işareti korunur. Yerel belge kimlikleri kontrol kayıtlarında takma adlarla, bilgisayara özgü proje yolları göreli yollarla gösterilir.
