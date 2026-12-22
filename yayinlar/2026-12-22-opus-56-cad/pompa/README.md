# Pistonlu pompa tahriki

[← Yayının tüm projeleri](../README.md) · [SolidCraft modeli](opus56-pompa-r1.sc) · [Montaj STEP](opus56-pompa-r1.step) · [Hesap ve CAD ölçümleri](OLCUM.md) · [Canlı yayın](https://www.youtube.com/watch?v=BYmoY9qsriU)

**Krank çeyrek tur döndüğünde piston tam yarı yolda mı?** Piston pimi 125 mm konumundan başlıyor. Krank 90° döndüğünde pim 96,825 mm konumuna ulaşıyor. Bu noktada strokun ortasını 3,175 mm geçmiş oluyor.

![Krank, biyel ve pistonun tam bir turu](opus56-pompa-r1.gif)

## Hareketi incelemek

Kaynak dosyayı SolidCraft'ta açıp `tur` hareket etüdünü oynatın. Yalnız krank sürülür. Pimler ve biyel bu dönüşü kılavuz içindeki pistonun doğrusal hareketine dönüştürür. `crank_r` krank yarıçapını, `rod_l` biyelin pim merkezleri arasındaki mesafeyi belirler. Kaydedilen modelde bu değerler 25 ve 100 mm'dir.

| Krank açısı | Hesaplanan pim X (mm) | CAD ölçümü (mm) |
|---:|---:|---:|
| 0° | 125,0000 | 125,0000 |
| 90° | 96,8246 | 96,8246 |
| 180° | 75,0000 | 75,0000 |
| 270° | 96,8246 | 96,8246 |
| 360° | 125,0000 | 125,0000 |

**Strok 50 mm.** Krank açısının başlangıcı +X, pozitif dönüş +Z yönünden bakınca saat yönünün tersidir. Piston piminin konumu, mil merkezinden X doğrultusunda ölçülür.

## Kontrol kapsamı

- 5° adımlı 73 duruşta 1.533 parça çifti ve açı birleşimi denetlendi. Bu örneklerde çakışma bulunmadı. Tarama sürekli hareketin tamamını kapsamaz.
- AP242 STEP, 0° konumunda yedi kapalı katı içerir. FreeCAD 26.3'te açıldığında yedi katı da geçerliydi. Toplam hacim SolidCraft'ta 527.210,57 mm³, FreeCAD'de 527.210,62 mm³ ölçüldü.
- Parametreler ve eklemler SolidCraft 0.59.0 kaynak dosyasındadır. Farklı ölçülerde girişimi yeniden tarayın. Deneme kopyasında `crank_r` 30 mm olduğunda biyel ile kılavuz çakıştı.
- Bu çalışma tahrik kinematiğini kapsar. Akış, yük ve dayanım incelenmedi. [Döngülü GIF](opus56-pompa-r1.gif) 72 karelik, 3,60 saniyelik taslak önizlemedir. Gösterim hızı bir çalışma devri belirtmez.
