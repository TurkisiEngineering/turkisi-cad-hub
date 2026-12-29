# ASTRA · STL taraması ile CAD modeli nerede ayrışıyor?

**[60 saniyelik animasyonu aç · MP4, 1080p](https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-29-astra-recadbench/stl-cad-sapma.mp4)** · [Sabit kare](stl-cad-sapma.jpg) · [Ölçümler](olcumler.csv) · [Yayın arşivi](../)

<a href="https://github.com/TurkisiEngineering/turkisi-cad-hub/raw/refs/heads/main/yayinlar/2026-12-29-astra-recadbench/stl-cad-sapma.mp4">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="stl-cad-sapma.jpg">
    <img src="stl-cad-sapma.gif" width="100%" alt="Dönen parçaların sol yarısı gri ham STL, sağ yarısı turuncu CAD. Yanındaki renk haritası iki yüzey arasındaki uzaklığı gösteriyor.">
  </picture>
</a>

Bir espresso makinesi ve bir diyaframlı pompadan alınan **10 parçayı** aynı açıdan karşılaştırdık. Solda gri yarı ham STL taramasını, turuncu yarı yeniden oluşturulan CAD modelini gösteriyor. Sağdaki haritada her renk, taranan yüzeyin CAD yüzeyine milimetre cinsinden uzaklığını gösteriyor. Mavi sıfıra yakın, kırmızı 0,50 mm ve üzeri. Renk ölçeği film boyunca sabit.

Örneğin **00:06**'da ısıtıcı bloğun üstündeki kabartma yazılara bakın. Taramada okunan bu yazıları CAD modelinde çizmedik. Aradaki farkı sağdaki haritada görebilirsiniz.

## Parça parça ölçümler

Toplam 300.000 örneğin medyan uzaklığı **0,054 mm**. Örneklerin **%96,0**'ı CAD yüzeyine en fazla 0,30 mm uzaklıkta. P95 sütunu, her parçada örneklerin %95'ini kapsayan uzaklık sınırını gösteriyor.

| Başlangıç | Kod | Parça | Medyan (mm) | P95 (mm) | ≤ 0,30 mm |
|---|---|---|---:|---:|---:|
| 00:00 | G04 | Conta desteği | 0,050 | 0,191 | %98,9 |
| 00:06 | H11 | Isıtıcı blok | 0,053 | 0,345 | %93,4 |
| 00:12 | H22 | Üç yollu valf | 0,057 | 0,250 | %97,5 |
| 00:18 | H24 | Debimetre | 0,071 | 0,302 | %94,9 |
| 00:24 | S03 | Buhar düğmesi | 0,037 | 0,311 | %94,3 |
| 00:30 | DR01 | Eksantrik göbek | 0,043 | 0,190 | %97,7 |
| 00:36 | DR02 | Yalpa plakası | 0,039 | 0,182 | %98,8 |
| 00:42 | HS01 | Motor yuvası | 0,048 | 0,223 | %98,2 |
| 00:48 | HS02 | Diyafram çerçevesi | 0,087 | 0,351 | %93,5 |
| 00:54 | HS04 | Pompa kafası | 0,073 | 0,354 | %92,9 |

## Nasıl ölçtük?

- Ham tarama ve modeli tarayıcının koordinatlarında tuttuk. İkisine aynı kamera hareketini uyguladık.
- Harita için her STL üçgeninin köşelerinden en yakın CAD üçgenine mutlak uzaklığı hesapladık. Üçgen içinde köşe değerlerini ara değerleme ile gösterdik. Renkler sapmanın yönünü göstermez.
- Tabloda her tarama için yüzey alanına göre eşit olasılıkla seçilen 30.000 noktayı kullandık. STEP yüzeylerini üçgenlere ayırırken kiriş sapmasını 0,008 mm aldık. [CSV dosyasında](olcumler.csv) daha hassas değerler var.
- Tarayıcının göremediği iç kanalları ve delik derinliklerini bu yöntemle doğrulayamıyoruz. Ölçümler görünür tarama yüzeyine ait. [ReCADBench Open](https://huggingface.co/spaces/mikbalarikan/recadbench-open) resmî puanı ayrı bir gizli referansla hesaplıyor.

**Kaynak** · [mikbalarikan, ReCADBench Open taramaları](https://huggingface.co/datasets/mikbalarikan/recadbench-inputs) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Ham taramalardan parametrik modeller oluşturduk ve karşılaştırma animasyonu için tarama yüzeylerini renklendirdik.
