# Altı istasyonlu burç montaj makinesi · r1

[← Yayının tüm projeleri](../README.md) · [SolidCraft modeli](opus56-mechanical-automation-r1.sc) · [Montaj STEP](opus56-mechanical-automation-r1.step) · [13 alt montaj](alt_montajlar/) · [Tasarım şartnamesi](DESIGN_SPEC.md) · [Canlı yayın](https://www.youtube.com/watch?v=BYmoY9qsriU)

Tek motor, dokuz kam ve Cenevre mekanizmasıyla döner tablayı ve istasyonları eş zamanlı çalıştırıyor. Makine, 40 mm çaplı iş parçasını yükler, merkezler, burcu deliğe yerleştirip presler, yüksekliği kontrol eder ve parçayı dışarı alır. Her çevrimde tabla 60° ilerler.

![Robot, döner tabla ve presin birlikte hareketi](gorseller/genel.gif)

**Bu sürümün kapsamı CAD ve kinematik gösterimdir.** İki saniyelik çevrim ve dolu tablada dakikada 30 parça tasarım hedefidir. Modeldeki nominal geçme, pres kuvveti ve sıkışma yükleri için [açık tasarım konularını](raporlar/EKSIKLER.md) okuyun. İmalat ve prototip doğrulaması yapılmadı.

## Hareketi izleyin

| [Şeffaf görünüş](gorseller/seffaf.gif) | [Cenevre mekanizması](gorseller/cenevre.gif) |
|---|---|
| ![Şeffaf görünüş](gorseller/seffaf.gif) | ![Döner tablanın indekslenmesi](gorseller/cenevre.gif) |

[Kam mili](gorseller/kam.gif) · [Robot](gorseller/robot.gif) · [Kavrayıcı](gorseller/kavrayici.gif) · [Magazin](gorseller/magazin.gif) · [Pres](gorseller/pres.gif) · [Tahliye](gorseller/tahliye.gif)

SolidCraft 0.59.0 kaynağında `Tum_makine` hareket etüdünü oynatın. Tek giriş `J_ana` eklemidir. Büyük açı değişimlerinde çözücü farklı bir konuma geçebildiği için en çok 24° adımlarla ilerleyin. Yaylar sabit boydadır. İş parçalarının el değiştirmesi, ana mil açısına göre [kopyaların görünürlüğü](araclar/gorunum.py) değiştirilerek gösterilir. Bu ek görünürlük işlemi olmadan etüt son görünürlük durumunu korur. GIF’ler hareketi gösterim hızında oynatır.

## Kontroller

[Bağımsız ölçüm raporunda](VERIFY_R1.md) 28 özelliğin tamamı tolerans içinde kaldı. [Ölçüm verileri](measured-r1.json) her değerin nasıl okunduğunu gösterir. Son mandal değişikliğinden sonra r1 üzerinde 16 açıda ek çakışma kontrolü yapıldı. Tam tarama önceki sürüme ait.

- Modelde 511 gövde vardır. Başlangıç konumunda gizli 19 taşıma kopyası çıkarılarak 492 katı STEP’e aktarıldı. FreeCAD 26.3’te ana montaj ve 13 alt montaj ayrı ayrı açıldı. Ana montajda 492 kapalı katı sayıldı. Alt montajların toplamı da 492.
- [SolidCraft aktarım raporu](EXCHANGE_R1.md) boyutları ve hacimleri karşılaştırır. Toplam zarf 630 × 580 × 690 mm. Hareket, eklemler ve parametreler için kaynak dosyayı kullanın.
- [Çakışma raporu](raporlar/CAKISMA_RAPORU.md) ilk turda 2° aralıklarla 180 konumu, sonraki beş turda 55 kritik konumu kapsar. Hesaplanamayan 12 teğet temas kaydı ve son modeldeki mandal değişikliği raporda belirtilmiştir. Örnekler arasındaki konumlar ve gerçek parça teması doğrulanmadı.

## Geometri ve hesaplar

| İnceleme | Dosyalar |
|---|---|
| Görünüşler | [Patlatılmış görünüş](views/opus56-mechanical-automation-r1-patlatilmis.png) · [Pres kesiti](views/opus56-mechanical-automation-r1-kesit-y0.png) · [Tüm görünümler](VIEWS.md) |
| Parçalar | [Malzeme listesi](raporlar/PARCA_LISTESI.md) · [CSV](raporlar/PARCA_LISTESI.csv) · [Parametreler](raporlar/PARAMETRELER.md) · [Çap değişimi](raporlar/PARAMETRE_TESTI.md) |
| Hareket | [Kinematik](raporlar/KINEMATIK_TABLO.md) · [Zamanlama](raporlar/ZAMANLAMA.md) · [Diyagram](raporlar/zaman_diyagrami.png) · [Kam profilleri](raporlar/KAM_RAPORU.md) |
| Tasarım kararları | [Kuvvet ve güç](raporlar/KUVVET_GUC.md) · [Düzeltmeler](raporlar/YAPILAN_DEGISIKLIKLER.md) · [Magazin sıkışması](raporlar/MAGAZIN_SIKISMA.md) · [Model günlüğü](MODEL_LOG.md) |

[Hesap dosyaları](hesap/) Python, NumPy, SciPy ve Matplotlib kullanır. Tarihsel raporlardaki kurulum adları, modelin geliştirilme adımlarını gösterir. Bu arşivde düzenlenebilir CAD dosyası ve teslim çıktıları yer alır. Rapor üreten betikler dosyaları yeniden yazabildiği için bir kopyada çalışın.
