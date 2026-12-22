# Tutucu · Girişim taraması

[Modele dön](README.md) · [Ölçümler](OLCUM.md)

Taslak rapor nominal geometrideki 22 kapanış konumunu kapsar.

## Özet

| id | büyüklük | hedef | ölçülen | sonuç |
|---|---|---|---|---|
| D44 | tamamlanan konum | 22 | 22 | GEÇTİ |
| D45 | çakışan konum (ortak hacim > 0.01 mm³) | 0 | 0 | GEÇTİ |
| D46 | denetlenemeyen çift, 22 konumun toplamı | 0 | 0 | GEÇTİ |
| D180 | pozitif kontrol ortak hacmi, mm³ | 73.442 ±1% | 73.44244230421323 | GEÇTİ |

En küçük sıfırdan büyük mesafe 0.149999993426504 mm, Kol-Sag ile Pim-Sag, i = 17. Bu, pim ile kol deliği arasındaki yüz başına 0.15 mm tasarım boşluğudur.

## 22 konum

Sayaç sütunları: (a) `inspect.interference`, (b) `inspect.clearance` (clearance 1000 mm). h, s, Y ve açıklık 6 ondalığa yuvarlanarak yazıldı, ham değerler JSON'dadır.
Pim-Ortak Y'si gövde silindirinin ekseninden, açıklık çene sınır kutularının iç uçlarından okundu.

| i | h | s | Pim-Ortak Y (ölçülen) | açıklık (ölçülen) | (a) checked / aday / mesh ile elenen / kesiştirilen | (a) unchecked / not_checked / skipped / excluded | (a) truncated / bütçe aşımı | (b) checked / pruned / unchecked / exact false | temas çifti | en küçük pozitif mesafe, mm (çift) | çakışan çift, mm³ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 30.000000 | 0.000000 | 30.000000 | 60.000000 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sol ile Pim-Ortak) | yok |
| 1 | 30.791288 | 0.791288 | 30.791288 | 58.788238 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 2 | 31.582576 | 1.582576 | 31.582576 | 57.525245 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 3 | 32.373864 | 2.373864 | 32.373864 | 56.208476 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 4 | 33.165151 | 3.165151 | 33.165151 | 54.835092 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 5 | 33.956439 | 3.956439 | 33.956439 | 53.401914 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 6 | 34.747727 | 4.747727 | 34.747727 | 51.905367 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 7 | 35.539015 | 5.539015 | 35.539015 | 50.341408 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 8 | 36.330303 | 6.330303 | 36.330303 | 48.705432 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 9 | 37.121591 | 7.121591 | 37.121591 | 46.992164 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 10 | 37.912878 | 7.912878 | 37.912878 | 45.195510 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.149999999 (Kol-Sag ile Pim-Sag) | yok |
| 11 | 38.704166 | 8.704166 | 38.704166 | 43.308373 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.149999999 (Kol-Sag ile Pim-Sag) | yok |
| 12 | 39.495454 | 9.495454 | 39.495454 | 41.322397 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.149999999 (Kol-Sag ile Pim-Sag) | yok |
| ek | 40.000000 | 10.000000 | 40.000000 | 40.000000 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.149999999 (Kol-Sag ile Pim-Sag) | yok |
| 13 | 40.286742 | 10.286742 | 40.286742 | 39.227643 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 14 | 41.078030 | 11.078030 | 41.078030 | 37.012120 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.149999998 (Kol-Sag ile Pim-Sag) | yok |
| 15 | 41.869318 | 11.869318 | 41.869318 | 34.661147 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.149999998 (Kol-Sag ile Pim-Sag) | yok |
| 16 | 42.660606 | 12.660606 | 42.660606 | 32.156408 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.149999996 (Kol-Sag ile Pim-Sag) | yok |
| 17 | 43.451893 | 13.451893 | 43.451893 | 29.474557 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.149999993 (Kol-Sag ile Pim-Sag) | yok |
| 18 | 44.243181 | 14.243181 | 44.243181 | 26.585015 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 19 | 45.034469 | 15.034469 | 45.034469 | 23.446362 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |
| 20 | 45.825757 | 15.825757 | 45.825757 | 20.000000 | 12 / 14 / 8 / 6 | 0 / 0 / 0 / 0 | hayır / hayır | 66 / 0 / 0 / 0 | 6 | 0.150000000 (Kol-Sag ile Pim-Sag) | yok |

Ölçülen Pim-Ortak Y'sinin h'den en büyük sapması 0.0 mm.

## Temas çiftleri

22 konumun hepsinde aynı altı çift temas halindedir. Hepsi beklenen oturma ya da sıkı geçme yüzeyidir (Ek C).

| çift | (b) mesafesi, en büyük | (a) ortak hacim, en büyük mm³ | 22 konumda (a) içinde kesiştirildi |
|---|---|---|---|
| Cene-Sag ile Pim-Sag | 0.0 | 0.0 | evet |
| Cene-Sol ile Pim-Sol | 0.0 | 0.0 | evet |
| Govde ile Kizak-Orta | 0.0 | 0.0 | evet |
| Govde ile Kizak-Sag | 0.0 | 0.0 | evet |
| Govde ile Kizak-Sol | 0.0 | 0.0 | evet |
| Pim-Ortak ile Surgu-Orta | 0.0 | 0.0 | evet |

(a) içinde kesiştirilmeyen ve (b) mesafesi 0 olan çift sayısı: 0.

## En dar geçişler, 22 konumun en küçüğü

| çift | mesafe, mm | i | h |
|---|---|---|---|
| Kol-Sag ile Pim-Sag | 0.149999993426504 | 17 | 43.451893 |
| Kol-Sol ile Pim-Sol | 0.14999999967196673 | 17 | 43.451893 |
| Kol-Sag ile Pim-Ortak | 0.14999999999998911 | 14 | 41.078030 |
| Kol-Sol ile Pim-Ortak | 0.14999999999998992 | 0 | 30.000000 |
| Cene-Sag ile Kizak-Sag | 0.1999999999999993 | 0 | 30.000000 |
| Cene-Sol ile Kizak-Sol | 0.1999999999999993 | 0 | 30.000000 |
| Kizak-Orta ile Surgu-Orta | 0.1999999999999993 | 0 | 30.000000 |
| Kol-Sag ile Kol-Sol | 0.4999999999999929 | 5 | 33.956439 |
| Cene-Sag ile Kol-Sag | 0.4999999999999929 | 1 | 30.791288 |
| Cene-Sol ile Kol-Sol | 0.4999999999999929 | 7 | 35.539015 |
| Kol-Sol ile Surgu-Orta | 0.49999999999999645 | 1 | 30.791288 |
| Cene-Sag ile Govde | 0.9999999999999964 | 0 | 30.000000 |
| Govde ile Surgu-Orta | 0.9999999999999964 | 0 | 30.000000 |
| Cene-Sol ile Govde | 1.0 | 0 | 30.000000 |
| Kol-Sag ile Surgu-Orta | 1.6390373444705428 | 17 | 43.451893 |
| Kizak-Sol ile Pim-Sol | 1.9999999999999964 | 9 | 37.121591 |
| Kizak-Orta ile Pim-Ortak | 1.9999999999999964 | 1 | 30.791288 |
| Kizak-Sag ile Pim-Sag | 2.0 | 0 | 30.000000 |
| Cene-Sol ile Kizak-Orta | 3.6055512754659698 | 20 | 45.825757 |
| Cene-Sag ile Kizak-Orta | 3.6055512755319783 | 20 | 45.825757 |

## Pozitif kontrol (D180)

Geçici kopyada `orta-surgu` üst sınırı `48 mm - h_open` ifadesine açıldı ve sürgü oraya sürüldü. Kopya kaydedilmedi.
Pim-Ortak Y = 48.0. (a) sorgusu 1 çakışma buldu: Kol-Sag ile Kol-Sol, ortak hacim 73.44244230421323 mm³. (b) sorgusu aynı çifte
73.44244230421323 mm³ verdi. Beklenen 73.442 mm³ ±1%: GEÇTİ. Yani iki sorgu da var olan bir çakışmayı görüyor.

## Bağımsız yineleme

22 konum ayrıca konum başına ayrı bir süreçte, kayıtlı duruştan doğrudan sürülerek ölçüldü. Tek süreçli taramada sabit parçaların 6 çifti önceki konumdan
alınıyordu (`pairs_reused`), bu yinelemede 0. Çakışan konum 0, denetlenemeyen çift 0, iki dizi arasındaki
en büyük mesafe farkı 1.402e-08 mm.

## Çalışma aralığı dışı, bilgi

Bu bölüm kabul ölçümü değildir. Geçici kopyada h, 10√21'in ötesine 0.1 mm, sonra 0.01 mm adımla sürüldü.
Kol-Sag ile Kol-Sol h = 46.835757 mm'de 0.003699351648619247 mm açıktır, h = 46.845757 mm'de 0.0023981817851422716 mm³ örtüşür.
0.01 mm³ eşiği ilk kez h = 46.855757 mm'de aşılır (0.01173815454938903 mm³). Örtüşme, kapalı uçtan 1.01 ile 1.02 mm sonra başlar.
Kaba bakışta h = 47.925757 mm'ye kadar başka çakışan çift çıkmadı.

## Yöntemin sınırları

- Tarama ayrık konumlardadır. Komşu konumlar arasında en çok 0.791288 mm vardır ve aradaki duruşlar ölçülmedi.
- Yalnız kapanış yönü tarandı. Serbestlik 1 olduğundan (D47) açılış aynı duruşlardan geçer, ama ayrıca taranmadı.
- (a) sorgusu 66 çiftin hepsini kesiştirmez. Çiftleri önce sınır kutusuyla, sonra mesh ile eler, her konumda yalnız 6 çifti kesin kesiştirdi. Geri kalan
  çiftlerin açık olduğu (b) sorgusunun kesin yüz mesafesinden bilinir.
- (b) sorgusu 1e-6 mm altındaki boşluğu temas (0) sayar. `exact` alanı yalnız mesafe mesh üzerinden ölçülürse `false` yazılır, hiçbir çiftte çıkmadı.
- Geometri nominaldir. Üretim toleransı, esneme, ısı, eklem boşluğunun yol açtığı eğilme ve kaçıklık katılmadı.
- Vidalar, tahrik bağlantısı, robot flanşı, uç dayamalar ve tutulacak parça modelde yoktur, onlarla girişim bilinmez.
