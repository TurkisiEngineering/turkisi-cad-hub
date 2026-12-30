# BRANKIO · Akvaryuma hava basan mouse

**Türkişi Engineering** · 30 Aralık 2026

<a href="https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-30-brankio/BRANKIO.mp4">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="gorsel/masa.jpg">
    <img src="gorsel/montaj.webp" width="100%" alt="BRANKIO mouse’u alt tabladan başlayarak parça parça birleşiyor: kart, pompa yuvası, kablo, teker, klavye ve kabuk.">
  </picture>
</a>

**Akvaryumun hava pompası mouse'un içine sığar mı?** 36,3 × 36,3 × 12 mm'lik bir kartuş, avucun altındaki boşluğa giriyor. Hava solungaçlardan içeri alınıyor, mouse kablosunun içinden masa istasyonuna, oradan tanka gidiyor. Mouse'un sırtında 36 tuşlu bir başparmak klavyesi, gövdesinde üç mikrofon var.

[**Film** · 50 sn](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-30-brankio/BRANKIO.mp4) · [**Bütün ürünün SolidCraft dosyası** · 57 MB](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-30-brankio/cad/BRANKIO.sc)

![Mouse, masa istasyonu ve akvaryum aynı masada](gorsel/masa.jpg)

## Havanın yolu

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="gorsel/kesit.jpg">
  <img src="gorsel/hava-yolu.webp" width="100%" alt="Mouse kesiti: ışıklı boncuklar havanın pompadan geçip hortumla kabloya ulaşmasını gösteriyor">
</picture>

Kartuşta hazır bir ultrasonik mikro pompa var. Hava, kartuşla yuva arasındaki contadan geçiyor; 2 mm'lik iç hortum tekerin altından geçip kabloya giriyor. Boncukların hızı gösterim amaçlıdır.

| Kesit | Pompa kartuşu |
|:---:|:---:|
| <img src="gorsel/kesit.jpg" width="420" alt="Mouse’un ortadan kesiti: solda pompa kartuşu, sağda teker ve hava hortumu"> | <img src="gorsel/kartus.jpg" width="420" alt="Turkuaz gövdeli pompa kartuşu, üstünde hava çıkışı contası"> |

## Mouse, klavye ve mikrofon

| Yandan | Klavye |
|:---:|:---:|
| <img src="gorsel/mouse-yan.jpg" width="420" alt="Mouse yandan, solungaç yarıkları ve üç yan tuş"> | <img src="gorsel/klavye.jpg" width="420" alt="Balık pulu biçimli 36 tuş"> |

120 × 68,8 × 38,6 mm. Kablosu hariç hesaplanan kütle 78,7 g; 75 g hedefini tutturamadık. Tuşlar balık pulu gibi iç içe diziliyor. Mouse'u kaldırıp iki elle tutunca başparmaklarla yazılıyor. Pompa kartuşu alttan, aletsiz çıkıyor.

![Mouse'un patlatılmış görünümü](gorsel/patlatma-mouse.jpg)

## Masa istasyonu ve tank kiti

| İstasyon | Tank klipsi |
|:---:|:---:|
| <img src="gorsel/istasyon.jpg" width="420" alt="Kabloyu yukarıda taşıyan masa istasyonu ve üstündeki kartuş yuvası"> | <img src="gorsel/klips.jpg" width="420" alt="Akvaryum camına takılan klips ve hava hortumu"> |

İstasyon mouse kablosunu bir kolla yukarıda taşıyor. Aynı pompa kartuşu istasyonun üstündeki yuvaya da giriyor; istasyonun kendi pili var. Böylece mouse kullanılmazken de hava verilebilmesi amaçlandı. Klips cama bir sıkma vidasıyla tutunuyor. Hortum çekilirse klipsten önce ayrılması için araya bir bağlantı konuldu.

![Tank, klips ve istasyon](gorsel/tank.jpg)

## Renkler

![Dört renk: Gece Suyu, Tancho, Aqua Splash ve Cam Karides](gorsel/renkler.jpg)

## Modeli açın

| Montaj | Gövde | SolidCraft dosyası |
|---|---:|---|
| Bütün ürün, 30 cm'lik tankla masa konumunda | 391 | [BRANKIO.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-30-brankio/cad/BRANKIO.sc) |
| Mouse | 230 | [Mouse.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-30-brankio/cad/Mouse.sc) |
| Pompa kartuşu | 30 | [Pompa_kartusu.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-30-brankio/cad/Pompa_kartusu.sc) |
| Masa istasyonu | 127 | [Istasyon.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-30-brankio/cad/Istasyon.sc) |
| Tank kiti | 31 | [Tank_kiti.sc](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-30-brankio/cad/Tank_kiti.sc) |

Diğer görseller: [önden](gorsel/mouse.jpg) · [alttan](gorsel/mouse-alt.jpg) · [arkadan](gorsel/mouse-arka.jpg)

## Tasarımın sınırları

Bu bir tasarım çalışması, satılan bir ürün değil. Prototip yapılmadı; hava debisi, basınç ve ses ölçülmedi. Hesaptaki hedef 25 cm su derinliğinde dakikada 0,25 litre hava. Ölçüler CAD'den, kütleler hesaptan geliyor.

Akvaryumun tek hava kaynağı olarak düşünülmedi, yalnız tatlı su için tasarlandı. Pompa 20 kHz üstünde çalışıyor; insan bunu genelde duymaz, kedi, köpek ve kemirgenler duyabilir. Mouse bağımsız bir ajan tarafından ayrıca denetlendi. İstasyonda çakışma taraması yapıldı, bağımsız inceleme son sürümde yinelenmedi. İstasyon görselleri, gövde içindeki son hortum ve ağırlık düzeltmelerinden önce alındı.

Modeller Claude Opus 5.6 ile SolidCraft'ta, görseller aynı CAD verisinden Blender'da hazırlandı.
