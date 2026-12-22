# Dragonfly X4 · dört kanatlı yusufçuk mikro robotu

[← Yayının tüm projeleri](../README.md) · [Yayını izle](https://www.youtube.com/watch?v=BYmoY9qsriU) · [SolidCraft ile Yusufçuk B1](../yusufcuk/) · [Kullanılan prompt](girdi/prompt.md) · [Yapım notları](NOTLAR.md)

22 Aralık 2026 canlı yayınında tek bir yazılı prompttan kuruldu. Claude Opus 5.6 iki çıktı hazırladı: tarayıcıda çalışan etkileşimli bir 3B simülasyon ve claude.ai içindeki 3D Builds'te bir CAD modeli.

![Dragonfly X4 simülasyonu](gorsel/arayuz.jpg)

| Patlatılmış montaj | Kanat kökü ve aktarım |
|---|---|
| ![Patlatılmış montaj](gorsel/patlatilmis.jpg) | ![Kanat kökü](gorsel/kanat-koku.jpg) |

> [!WARNING]
> **Bu bir kavram tasarımıdır, uçabildiği gösterilmedi.** Kaldırma, itki, dayanım ve pil süresi hesaplanmadı. Aktüatör, pil, kart, sensör ve bağlantı elemanları kavramsaldır. Üretimden önce tasarımı yetkin birine kontrol ettirin.

## Hemen deneyin

- **Kurulumsuz:** [dragonfly-x4-tek-dosya.html](dragonfly-x4-tek-dosya.html) dosyasını indirip tarayıcıda açın. İnternet gerekmez.
- **Kaynaktan:** `uygulama/` klasöründe `python -m http.server` çalıştırıp `http://localhost:8000` adresini açın. Modüller `file://` üzerinden yüklenmez.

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
