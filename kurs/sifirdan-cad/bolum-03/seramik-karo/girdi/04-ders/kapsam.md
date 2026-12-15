# Seramik karo | R1 ders kararları

Bu metin örnek çalışmanın sınırlarını belirler. İlan sahibinin üretim şartnamesinden ayrı tut.

## Nominal model

- Rev C paftasının yazılı ölçüleri esas. 150 × 150 mm dış sınır sabit. İç ölçüler, paftada belirtildiği gibi fotoğraftan tahmin edilmiş nominal değerlerdir. Ders için bu nominal yerleşimi aynen uygula.
- Planın sol alt köşesi X=0, Y=0. X sağa, Y yukarı, Z ön yüze doğru. Arka yüzü düz ve Z=0 kabul et. İlandaki 7–12 mm aralığının iki ucunu bitmiş karonun en ince ve en kalın bölgeleri olarak al. Paftadaki kotlar en alçak görünen yüzün üstünden ölçülüyor.
- İlk modelde kenarlar keskin, yan yüzler düşey olsun. Fotoğraftan radyüs, eğim, sır kalınlığı, pişme payı veya arka kanal türetme. Bunlar üretim öncesi açık konulardır.
- Sıfır kotlu alanlar dolu kalacak. Çapraz bandın iki kenarını kendi uçlarına göre kur. Paralellik veya 45° şartı ekleme.

## Bağımsız kontrol

1. `RE_INTAKE.md` içinde paftadaki iki eğik kenarın üzerindeki yazılı uzunlukları bağımsız kontrol için ayır. Modeli sadece yatay ve düşey ölçü zincirleriyle tanımla. `PARAM_TABLE.md` içinde ölçünün kesin mi tahmini mi olduğunu göster.
2. Her kotun plandaki toplam alanını ve her alanın hacme katkısını CAD kurulmadan önce hesapla. İç içe geçmiş alanları iki defa toplama. Alt ve sağ ölçü zincirlerini dış sınırla karşılaştır.
3. İnceleyen ajan `DEVIATION_R1.md` için eğik kenarların boyunu modelden ölçüp paftadaki kontrol ölçüleriyle karşılaştırsın. Bu kontrol nominal pafta uyumu içindir. Fotoğraftaki gerçek parçaya fiziksel uyum kanıtı sayılmaz.

## Sayısal kabul

| Özellik | Ders ölçütü |
|---|---|
| Dış sınır, iç nominal düz ölçüler, kot ve V2–V4 eksen uçları | `±0.05` mm |
| Ondalığa yuvarlanmış bağımsız iki eğik ölçü | `±0.10` mm |
| V0 ve V5 | Bir geçerli katı, adet farkı 0 |
| V1 | Elle hesaplanan nominal hacimden en çok `±0.1%` fark |
| STEP | Kaynağa göre katı sayısı farkı 0, hacim `±0.1%`, eksen uçları ve kontrol ölçüleri `±0.01` mm |

Ders alıcısı build123d. Yeniden okunabilen AP214 veya AP242 kabul edilir. Gerçek şemayı dosya başlığından doğrula. PMI gerekmiyor. Eşikler sayısal kontrol içindir, imalat toleransı belirtilmedi.
