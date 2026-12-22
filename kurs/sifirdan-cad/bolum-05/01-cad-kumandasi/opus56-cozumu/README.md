# CAD kumandası · Claude Opus 5.6 ve SolidCraft

`AJAN.txt` görevinin canlı yayında, açık SolidCraft penceresinde MCP ile yapılmış çözümü. Kasa gerçek STEP parçalarının çevresinde sıfırdan tasarlandı; `ornek-cozum` kullanılmadı.

![Kumandanın izometrik görünüşü](gorseller/izo.png)

> **Taslak.** İlk bağımsız inceleme düzeltme istedi, düzeltmeler bu sürümde. Son sürüm ikinci kez bağımsız incelenmedi ve henüz basılmadı. Ayrıntı: [doğrulama özeti](VERIFY.md).

![Patlatma, tuşlar ve kadranın hareketi](kumanda-hareket.gif)

## Dosyalar

| dosya | içerik |
|---|---|
| [Kumanda.sc](Kumanda.sc) | düzenlenebilir parametrik SolidCraft modeli |
| [Kumanda.step](Kumanda.step) | elektronikler dahil tam montaj, 190 katı |
| [Govde.step](Govde.step) | yalnız tasarlanan mekanik parçalar |
| [Yerlesim.step](Yerlesim.step) | yalnız kaynak parçaların yerleşimi |
| [parcalar/](parcalar) | yedi parça için STEP ve baskı yönünde STL |
| [BOM.csv](BOM.csv) | parça listesi |
| [MONTAJ_VE_URETIM.md](MONTAJ_VE_URETIM.md) | montaj, sökme ve üretim notları |
| [DESIGN_SPEC.md](DESIGN_SPEC.md) | gereksinimler, ölçüler, varsayımlar |
| [kumanda-hareket.mp4](kumanda-hareket.mp4) | hareketin videosu |

## Tasarım

- Dış ölçü 100 × 58 × 32 mm.
- Üç özgün kapak: izometrik, kesit, ekrana sığdır. Kadran yakınlaştırır; basınca görünümü sıfırlar.
- Üst plaka dört gizli M3 vidayla alttan bağlanır.
- QT Py'yi plakadaki iki yastık USB-C kabuğunun ve STEMMA soketinin üstünden tutar. Lehim delikleri açık kalır.
- Kapak sıkılığı `h_sikma`, anahtar yuvası `a_mx` parametresiyle yazıcına göre ayarlanır.

| X=-15 kesiti | Y=1 kesiti |
|---|---|
| ![Orta tuş ve USB-C kesiti](gorseller/kesit-x-15.png) | ![Enkoder ve kadran kesiti](gorseller/kesit-y1.png) |

![Patlatılmış montaj](gorseller/patlatilmis.png)

## Basmadan önce

MX yuvası, kapak artısı, kadran D deliği ve insert deliği için küçük deneme parçaları bas. Kapaklar için SLA önerilir. Pin ataması ve yazılım bu klasörde yok.

QT Py ve enkoder Adafruit'in, anahtar KiSwitch'in STEP dosyalarıdır. [Kaynaklar ve lisanslar](../KAYNAKLAR.md)
