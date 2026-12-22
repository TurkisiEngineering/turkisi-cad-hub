# Dragonfly X4 · dört kanatlı yusufçuk mikro robotu

[← Yayının tüm projeleri](../README.md) · [Yayını izle](https://www.youtube.com/watch?v=BYmoY9qsriU) · [SolidCraft ile Yusufçuk B1](../yusufcuk/) · [Kullanılan prompt](girdi/prompt.md) · [Yapım notları](NOTLAR.md)

22 Aralık 2026 canlı yayınında tek bir yazılı prompttan kuruldu. Claude Opus 5.6 iki çıktı hazırladı: tarayıcıda çalışan etkileşimli bir 3B simülasyon ve claude.ai içindeki 3D Builds'te bir CAD modeli.

<p align="center">
  <a href="https://turkisiengineering.github.io/turkisi-cad-hub/dragonfly-x4/">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="gorsel/dragonfly-x4-onizleme.png">
      <img src="gorsel/dragonfly-x4.webp" width="100%" alt="Dragonfly X4’ün dört kanadı 90° faz farkıyla çırpılıyor. Mavi ve yeşil izler kanat uçlarının yolunu gösteriyor.">
    </picture>
  </a>
</p>

[**Canlı demo →**](https://turkisiengineering.github.io/turkisi-cad-hub/dragonfly-x4/) · [Çevrimdışı sürüm (ZIP)](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-22-opus-56-cad/dragonfly-x4/dragonfly-x4.zip) · [Tam kontrol panelini gör](gorsel/arayuz.jpg) · [Montaj STEP dosyası](cad/dragonfly-x4-montaj.step)

Önizlemede arka kanat çifti, ön çiftten 90° önde. Modeldeki 30 Hz’lik hareketin bir çevrimi burada iki saniye sürüyor. Renkli izler kanat uçlarının yörüngelerini gösteriyor.

| Patlatılmış montaj | Kanat kökü ve aktarım |
|---|---|
| ![Patlatılmış montaj](gorsel/patlatilmis.jpg) | ![Kanat kökü](gorsel/kanat-koku.jpg) |

> [!WARNING]
> **Bu bir kavram tasarımıdır, uçabildiği gösterilmedi.** Kaldırma, itki, dayanım ve pil süresi hesaplanmadı. Aktüatör, pil, kart, sensör ve bağlantı elemanları kavramsaldır. Üretimden önce tasarımı yetkin birine kontrol ettirin.

## Hemen deneyin

1. [Canlı demoyu açın](https://turkisiengineering.github.io/turkisi-cad-hub/dragonfly-x4/). WebGL 2 destekleyen bir tarayıcı yeterli.
2. **Sunumu başlat** ile 60 saniyelik turu izleyin. **Sunumu durdur** ile turdan çıkıp **Kanat kökü** veya **İç aktarım** görünümünü seçin.
3. **Karşı faz 180°** ile **Eşzamanlı 0°** arasında geçiş yapın. Dar ekranlarda bu seçenekler **Kontrol** panelinde. **Tek kare ilerlet** her basışta çevrimi 5° ilerletir.

**Çevrimdışı kullanım** için [ZIP dosyasını indirin](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-22-opus-56-cad/dragonfly-x4/dragonfly-x4.zip), çıkarın ve `dragonfly-x4-tek-dosya.html` dosyasını tarayıcıda açın.

[Tek HTML dosyasını](dragonfly-x4-tek-dosya.html) doğrudan da indirebilirsiniz. Kaynak kodla çalışmak için `uygulama/` klasöründe `python -m http.server` çalıştırıp `http://localhost:8000` adresini açın.

Fareyle döndürün, tekerlekle yakınlaşın, bir parçaya tıklayıp bilgisini okuyun. Kısayollar: boşluk oynatır ya da duraklatır, sağ ok 5° ilerletir, Esc sunumu bitirir.

## Doğrulama

Uygulamadaki **Doğrulama** sekmesi bu değerleri açılışta hesaplar. "Model" sütunu ekrandaki 3B nesnelerin dönüşüm matrislerinden okunur.

| Kontrol | Hedef | Model | Sonuç |
|---|---:|---:|---|
| Ön φ / θ, t = 0 | 0° / 20° | 0,000° / 20,000° | geçti |
| Arka φ / θ, t = 0 | 30° / 0° | 30,000° / 0,000° | geçti |
| Arka uç yüksekliği, t = 0 | 20,915 mm | 20,915 mm | geçti |
| Ön uç yüksekliği, t = T/4 | 22,085 mm | 22,085 mm | geçti |
| Ön / arka kanat alanı | 371,83 / 511,37 mm² | 371,83 / 511,36 mm² | geçti |
| Kanat açıklığı | 100,34 mm | 100,34 mm | geçti |
| Gövde boyu / eni | 50 / 8 mm | 50,01 / 8,00 mm | geçti |
| Kanat sınırı dışında kalan damar köşesi | 0 | 0 | geçti |

Bunlar geometrik kontrollerdir, deney sonucu değildir. Gövde eni, köklere uzanan menteşe braketlerini kapsamaz.

## Dosyalar

| Klasör | İçerik |
|---|---|
| [uygulama/](uygulama/) | Three.js uygulamasının kaynağı, 14 modül. Kütüphane ve yazı tipi `vendor/` içinde |
| [cad/](cad/) | [Montaj STEP'i](cad/dragonfly-x4-montaj.step) (77 parça, mm) ve 3D Builds kaynakları |
| [veri/](veri/) | Çözücü için dışa aktarımlar, aşağıda |
| [girdi/](girdi/) | Yayında verilen prompt |

| Veri | Birim | Not |
|---|---|---|
| [hareket_361_si.csv](veri/hareket_361_si.csv) | SI | 361 örnek × 4 kanat, 1° faz adımı |
| [kanat_dugumleri_m.csv](veri/kanat_dugumleri_m.csv), [kanat_ucgenleri.csv](veri/kanat_ucgenleri.csv) | m | orta yüzey ağı |
| `kanat_FL/FR/HL/HR_m.obj` | m | orta yüzey |
| `kanat_FL/FR/HL/HR_mm.stl` | **mm** | 0,010 mm kalınlıkta kapalı katı |
| [dragonfly_x4_montaj.glb](veri/dragonfly_x4_montaj.glb) | m, +Y yukarı | uygulamadaki montaj |
| [dragonfly_x4_parametreler.json](veri/dragonfly_x4_parametreler.json) | SI | parametreler ve işaret kuralları |

## Bilmeniz gerekenler

- **Uygulama ile CAD modelinin mekanizması farklı.** Kanat geometrisi, kökler ve ana ölçüler aynı. Uygulamada doğrusal aktüatör, CAD modelinde motor ve krank var. Ayrıntı: [NOTLAR](NOTLAR.md#iki-ayrı-mekanizma).
- **Esnek kanat kipi yalnız gösterimdir.** Yapısal denklem çözülmez.
- **Kare hızı gerçek ekran kartında ölçülmedi.** Uygulama yavaşlarsa kaliteyi kendisi düşürür.
