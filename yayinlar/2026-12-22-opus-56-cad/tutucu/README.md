# Simetrik robot tutucu

[← Yayının tüm projeleri](../README.md) · [SolidCraft modeli](opus56-tutucu-r1.sc) · [Montaj STEP](opus56-tutucu-r1.step) · [Hesap ve CAD ölçümleri](OLCUM.md) · [Girişim taraması](GIRISIM.md) · [Canlı yayın](https://www.youtube.com/watch?v=BYmoY9qsriU)

Orta sürgü 15,826 mm ilerlediğinde iki çene birbirine yaklaşır. Net açıklık 60 mm'den 20 mm'ye iner. Üç ölçüm konumunda da kavrama merkezi X = 0 ekseninde kalır.

![Orta sürgüyle kapanan ve yeniden açılan paralel çeneler](opus56-tutucu-r1.gif)

## Hareketi incelemek

Kaynak dosyayı SolidCraft'ta açıp `kapan-ac` hareket etüdünü oynatın. İki bağlantı kolu, ortak pime farklı Z yüksekliklerinde bağlanır. Kolun pim merkezleri arası 50 mm (`link_l`). Her çenenin kavrama yüzü kendi piminden içeri doğru 10 mm ötelenir (`jaw_in`).

Ortak pimin Y koordinatı *h* ile gösterildiğinde net açıklık milimetre cinsinden `2 × (√(50² − h²) − 10)` olur.

| h (mm) | Açıklık hesabı (mm) | CAD açıklığı (mm) | Merkez X (mm) | Paralellik sapması |
|---:|---:|---:|---:|---:|
| 30 | 60,000 | 60,000 | 0,000 | 0,000° |
| 40 | 40,000 | 40,000 | 0,000 | 0,000° |
| 10√21 ≈ 45,826 | 20,000 | 20,000 | 0,000 | 0,000° |

## Kontrol kapsamı

- Kapanışta eşit aralıklı 21 konum ve ayrıca h = 40 mm denetlendi. Bu 22 örnekte çakışma bulunmadı. Çalışma aralığının dışındaki h = 48 mm denemesinde iki kolun kesiştiği doğrulandı.
- AP242 STEP, h = 30 mm açık konumunda 12 kapalı katı içerir. FreeCAD 26.3'te açıldığında 12 katı da geçerliydi. SolidCraft ve FreeCAD toplam hacmi 227.321,89 mm³ ölçtü.
- Parametreler, eklemler ve hareket SolidCraft 0.59.0 kaynak dosyasındadır. Robot flanşı, sürgü tahrik bağlantısı, uç dayamalar, montaj vidaları ve tutulacak parça kapsam dışındadır. Kavrama kuvveti hesaplanmadı.
- [GIF](opus56-tutucu-r1.gif) 61 karelik, 3,05 saniyelik bir önizlemedir. Kaynak incelemesinde GIF, ölçüm tablosu ve girişim raporu ek taslak olarak işaretlendi. Bunlar nominal hareketi açıklar.
